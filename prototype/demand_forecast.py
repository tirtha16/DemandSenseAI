"""
DemandSenseAI — Demand Forecasting Engine
Generates SKU-level demand forecasts using LightGBM on synthetic retail data.
Produces 7-day, 30-day, and 90-day horizon forecasts with confidence intervals.
"""

import numpy as np
import pandas as pd
import lightgbm as lgb
from datetime import datetime, timedelta
import warnings
warnings.filterwarnings("ignore")


# ---------------------------------------------------------------------------
# Synthetic data generator
# ---------------------------------------------------------------------------

def generate_sku_data(
    sku_id: str,
    category: str,
    n_days: int = 730,
    base_demand: float = 100.0,
    trend: float = 0.05,
    noise_level: float = 0.15,
    has_promo_weeks: bool = True,
) -> pd.DataFrame:
    """
    Generate synthetic daily demand data for one SKU.
    Simulates trend, weekly seasonality, annual seasonality,
    promotional lifts, and random noise.
    """
    np.random.seed(abs(hash(sku_id)) % (2**31))
    dates = [datetime(2024, 1, 1) + timedelta(days=i) for i in range(n_days)]

    demand = []
    for i, date in enumerate(dates):
        # Trend component
        trend_component = base_demand * (1 + trend * i / 365)

        # Weekly seasonality (weekends +20%)
        weekly = 1.2 if date.weekday() >= 5 else 1.0

        # Annual seasonality (Fourier)
        annual = 1 + 0.3 * np.sin(2 * np.pi * date.timetuple().tm_yday / 365)

        # Promotional lift (random 2-week windows)
        promo = 1.0
        if has_promo_weeks and (i % 90) < 14:
            promo = 1.35

        # Random noise
        noise = np.random.normal(1.0, noise_level)

        value = max(0, trend_component * weekly * annual * promo * noise)
        demand.append(round(value, 1))

    return pd.DataFrame({
        "date": dates,
        "sku_id": sku_id,
        "category": category,
        "demand": demand,
    })


def build_feature_matrix(df: pd.DataFrame) -> pd.DataFrame:
    """
    Engineer time-series features from raw demand data.
    Lag features, rolling statistics, and calendar features.
    """
    df = df.sort_values("date").copy()

    # Lag features
    for lag in [7, 14, 21, 28, 56, 91]:
        df[f"lag_{lag}"] = df["demand"].shift(lag)

    # Rolling statistics
    for window in [7, 14, 28]:
        df[f"rolling_mean_{window}"] = df["demand"].shift(1).rolling(window).mean()
        df[f"rolling_std_{window}"]  = df["demand"].shift(1).rolling(window).std()

    # Calendar features
    df["dayofweek"]  = df["date"].dt.dayofweek
    df["month"]      = df["date"].dt.month
    df["dayofyear"]  = df["date"].dt.dayofyear
    df["is_weekend"] = (df["dayofweek"] >= 5).astype(int)
    df["quarter"]    = df["date"].dt.quarter

    # Fourier seasonality (annual cycle)
    df["sin_annual"] = np.sin(2 * np.pi * df["dayofyear"] / 365)
    df["cos_annual"] = np.cos(2 * np.pi * df["dayofyear"] / 365)

    return df.dropna()


# ---------------------------------------------------------------------------
# Model training
# ---------------------------------------------------------------------------

FEATURE_COLS = [
    "lag_7", "lag_14", "lag_21", "lag_28", "lag_56", "lag_91",
    "rolling_mean_7", "rolling_mean_14", "rolling_mean_28",
    "rolling_std_7", "rolling_std_14", "rolling_std_28",
    "dayofweek", "month", "dayofyear", "is_weekend", "quarter",
    "sin_annual", "cos_annual",
]


def train_model(df: pd.DataFrame) -> lgb.LGBMRegressor:
    """Train a LightGBM model on all but the last 90 days."""
    cutoff = df["date"].max() - timedelta(days=90)
    train = df[df["date"] <= cutoff]

    model = lgb.LGBMRegressor(
        n_estimators=400,
        learning_rate=0.05,
        num_leaves=31,
        subsample=0.8,
        colsample_bytree=0.8,
        random_state=42,
        verbose=-1,
    )
    model.fit(train[FEATURE_COLS], train["demand"])
    return model


# ---------------------------------------------------------------------------
# Forecasting
# ---------------------------------------------------------------------------

def generate_forecast(
    model: lgb.LGBMRegressor,
    df: pd.DataFrame,
    horizon_days: int = 30,
) -> pd.DataFrame:
    """
    Recursively forecast `horizon_days` into the future.
    Returns a DataFrame with date, predicted demand, and confidence bands.
    """
    history = df.copy()
    forecasts = []
    last_date = history["date"].max()

    for step in range(1, horizon_days + 1):
        next_date = last_date + timedelta(days=step)

        # Build a one-row feature vector from rolling history
        row = {
            "date": next_date,
            "sku_id": history["sku_id"].iloc[0],
            "category": history["category"].iloc[0],
            "demand": np.nan,
        }
        temp = pd.concat([history, pd.DataFrame([row])], ignore_index=True)
        temp = build_feature_matrix(temp)
        latest = temp[temp["date"] == next_date]

        if latest.empty or not all(c in latest.columns for c in FEATURE_COLS):
            continue

        pred = float(model.predict(latest[FEATURE_COLS])[0])

        # Simple quantile-based confidence interval (±1 and ±1.96 std of recent errors)
        recent_std = history["demand"].tail(28).std()
        forecasts.append({
            "date": next_date,
            "forecast": max(0, round(pred, 1)),
            "lower_80": max(0, round(pred - 1.28 * recent_std, 1)),
            "upper_80": max(0, round(pred + 1.28 * recent_std, 1)),
            "lower_95": max(0, round(pred - 1.96 * recent_std, 1)),
            "upper_95": max(0, round(pred + 1.96 * recent_std, 1)),
        })

        # Append forecast to history for recursive prediction
        row["demand"] = pred
        history = pd.concat([history, pd.DataFrame([row])], ignore_index=True)

    return pd.DataFrame(forecasts)


# ---------------------------------------------------------------------------
# Evaluation
# ---------------------------------------------------------------------------

def calculate_mape(actual: pd.Series, predicted: pd.Series) -> float:
    """Mean Absolute Percentage Error — ignores zero actuals."""
    mask = actual != 0
    return float(np.mean(np.abs((actual[mask] - predicted[mask]) / actual[mask])) * 100)


def evaluate_model(model: lgb.LGBMRegressor, df: pd.DataFrame) -> dict:
    """Hold-out evaluation on last 30 days vs naive seasonal baseline."""
    cutoff = df["date"].max() - timedelta(days=30)
    test = df[df["date"] > cutoff].copy()
    train_feat = df[df["date"] <= cutoff]

    if test.empty or train_feat.empty:
        return {}

    model_preds = model.predict(test[FEATURE_COLS])
    naive_preds = test["lag_28"].values  # naive: same day 4 weeks ago

    model_mape = calculate_mape(test["demand"], pd.Series(model_preds))
    naive_mape  = calculate_mape(test["demand"], pd.Series(naive_preds))
    improvement = ((naive_mape - model_mape) / naive_mape) * 100

    return {
        "model_mape": round(model_mape, 2),
        "naive_mape": round(naive_mape, 2),
        "mape_improvement_pct": round(improvement, 1),
    }


# ---------------------------------------------------------------------------
# Demo runner
# ---------------------------------------------------------------------------

DEMO_SKUS = [
    {"sku_id": "SKU-001", "category": "Electronics",   "base_demand": 150, "trend": 0.08},
    {"sku_id": "SKU-002", "category": "Apparel",        "base_demand": 80,  "trend": 0.02},
    {"sku_id": "SKU-003", "category": "Grocery",        "base_demand": 300, "trend": 0.01},
    {"sku_id": "SKU-004", "category": "Home & Garden",  "base_demand": 50,  "trend": 0.05},
]


def run_demo():
    print("\nDemandSenseAI — Forecasting Engine Demo")
    print("=" * 55)

    for sku_cfg in DEMO_SKUS:
        sku_id   = sku_cfg["sku_id"]
        category = sku_cfg["category"]

        print(f"\nSKU: {sku_id}  |  Category: {category}")

        # Generate data, build features, train model
        raw_df    = generate_sku_data(**sku_cfg)
        feat_df   = build_feature_matrix(raw_df)
        model     = train_model(feat_df)
        eval_metrics = evaluate_model(model, feat_df)

        print(f"  Model MAPE        : {eval_metrics.get('model_mape', 'N/A')}%")
        print(f"  Naive MAPE        : {eval_metrics.get('naive_mape', 'N/A')}%")
        print(f"  MAPE Improvement  : {eval_metrics.get('mape_improvement_pct', 'N/A')}%")

        # Generate 30-day forecast
        forecast_df = generate_forecast(model, feat_df, horizon_days=30)

        print(f"\n  30-Day Forecast (first 7 days):")
        print(f"  {'Date':<14} {'Forecast':>10} {'80% CI':>20} {'95% CI':>20}")
        print(f"  {'-'*64}")
        for _, row in forecast_df.head(7).iterrows():
            date_str = row["date"].strftime("%Y-%m-%d")
            ci80 = f"[{row['lower_80']} – {row['upper_80']}]"
            ci95 = f"[{row['lower_95']} – {row['upper_95']}]"
            print(f"  {date_str:<14} {row['forecast']:>10.1f} {ci80:>20} {ci95:>20}")

    print("\n" + "=" * 55)
    print("Demo complete. Use explanation_generator.py for NL explanations.")


if __name__ == "__main__":
    run_demo()
