"""
DemandSenseAI — External Signals Integration
Fetches macroeconomic indicators from the FRED API (free, no auth required for basic series)
and demonstrates how external signals are prepared for the forecasting pipeline.
"""

import requests
import pandas as pd
from datetime import datetime, timedelta


FRED_BASE_URL = "https://api.stlouisfed.org/fred/series/observations"

# Key macro series used as demand signals
FRED_SERIES = {
    "consumer_sentiment":  "UMCSENT",   # University of Michigan Consumer Sentiment
    "retail_sales":        "RSXFS",     # Advance Retail Sales (ex food services)
    "unemployment_rate":   "UNRATE",    # US Unemployment Rate
    "cpi_all_items":       "CPIAUCSL",  # Consumer Price Index
    "personal_income":     "PI",        # Personal Income
}


def fetch_fred_series(
    series_id: str,
    api_key: str,
    start_date: str = None,
    end_date: str = None,
) -> pd.DataFrame:
    """
    Fetch a FRED data series and return it as a tidy DataFrame.
    Requires a free FRED API key from https://fred.stlouisfed.org/docs/api/api_key.html
    """
    params = {
        "series_id":        series_id,
        "api_key":          api_key,
        "file_type":        "json",
        "observation_start": start_date or "2022-01-01",
        "observation_end":   end_date or datetime.today().strftime("%Y-%m-%d"),
    }

    response = requests.get(FRED_BASE_URL, params=params, timeout=10)
    response.raise_for_status()
    data = response.json()

    observations = data.get("observations", [])
    if not observations:
        return pd.DataFrame(columns=["date", series_id])

    df = pd.DataFrame(observations)[["date", "value"]]
    df.columns = ["date", series_id]
    df["date"] = pd.to_datetime(df["date"])
    df[series_id] = pd.to_numeric(df[series_id], errors="coerce")
    return df.dropna()


def fetch_all_macro_signals(api_key: str) -> pd.DataFrame:
    """
    Fetch all configured FRED series and merge into a single wide DataFrame.
    """
    dfs = []
    for label, series_id in FRED_SERIES.items():
        try:
            df = fetch_fred_series(series_id, api_key)
            df = df.rename(columns={series_id: label})
            dfs.append(df)
            print(f"  ✓ Fetched {label} ({series_id}): {len(df)} observations")
        except Exception as e:
            print(f"  ✗ Failed to fetch {label} ({series_id}): {e}")

    if not dfs:
        return pd.DataFrame()

    merged = dfs[0]
    for df in dfs[1:]:
        merged = pd.merge(merged, df, on="date", how="outer")

    return merged.sort_values("date").reset_index(drop=True)


def compute_signal_features(macro_df: pd.DataFrame) -> pd.DataFrame:
    """
    Compute derived features from raw macro signals:
    - Month-over-month % change for each series
    - Rolling 3-month trend direction
    These features are merged with SKU demand data before model training.
    """
    df = macro_df.copy()
    numeric_cols = df.select_dtypes(include="number").columns

    for col in numeric_cols:
        df[f"{col}_mom_pct"] = df[col].pct_change() * 100
        df[f"{col}_trend_3m"] = df[col].rolling(3).mean()

    return df


def print_signal_summary(df: pd.DataFrame):
    """Print a summary of the latest macro signal values."""
    if df.empty:
        print("No macro data available.")
        return

    latest = df.dropna().iloc[-1]
    print("\n  Latest Macro Signal Values:")
    print(f"  {'Signal':<30} {'Value':>12} {'MoM %':>10}")
    print(f"  {'-'*54}")
    for col in FRED_SERIES.keys():
        if col in df.columns:
            val = latest.get(col, float("nan"))
            mom = latest.get(f"{col}_mom_pct", float("nan"))
            mom_str = f"{mom:+.2f}%" if pd.notna(mom) else "N/A"
            val_str = f"{val:.2f}" if pd.notna(val) else "N/A"
            print(f"  {col:<30} {val_str:>12} {mom_str:>10}")


# ---------------------------------------------------------------------------
# Mock mode — used when no API key is available (for demo purposes)
# ---------------------------------------------------------------------------

def generate_mock_signals(n_months: int = 24) -> pd.DataFrame:
    """
    Generate realistic-looking synthetic macro signal data
    for demonstration when no FRED API key is available.
    """
    import numpy as np
    np.random.seed(42)

    dates = pd.date_range(
        end=datetime.today().replace(day=1),
        periods=n_months,
        freq="MS",
    )

    df = pd.DataFrame({"date": dates})
    df["consumer_sentiment"] = 68 + np.cumsum(np.random.normal(0, 1.5, n_months))
    df["retail_sales"]       = 520 + np.cumsum(np.random.normal(2, 5, n_months))
    df["unemployment_rate"]  = np.clip(4.2 + np.cumsum(np.random.normal(0, 0.1, n_months)), 3.0, 8.0)
    df["cpi_all_items"]      = 310 + np.cumsum(np.random.normal(0.5, 0.3, n_months))
    df["personal_income"]    = 20000 + np.cumsum(np.random.normal(50, 30, n_months))

    return compute_signal_features(df)


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    import os

    api_key = os.environ.get("FRED_API_KEY")

    if api_key:
        print("\nDemandSenseAI — Fetching Live FRED Macro Signals")
        print("=" * 55)
        macro_df = fetch_all_macro_signals(api_key)
        features_df = compute_signal_features(macro_df)
        print_signal_summary(features_df)
        print(f"\n  Total observations: {len(features_df)}")
        print(f"  Date range: {features_df['date'].min().date()} → {features_df['date'].max().date()}")
    else:
        print("\nFRED_API_KEY not set — running in mock mode.")
        print("Get a free key at: https://fred.stlouisfed.org/docs/api/api_key.html\n")
        mock_df = generate_mock_signals()
        print_signal_summary(mock_df)
        print(f"\n  Mock data: {len(mock_df)} monthly observations generated.")
