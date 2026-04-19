"""
DemandSenseAI — Forecast Explanation Generator
Uses the Claude API to convert structured forecast metadata
(feature importances, signals) into plain-English explanations
that demand planners can understand and trust.
"""

import os
import json
import anthropic
from demand_forecast import (
    generate_sku_data,
    build_feature_matrix,
    train_model,
    generate_forecast,
    evaluate_model,
    DEMO_SKUS,
)

client = anthropic.Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY"))

EXPLANATION_SYSTEM_PROMPT = """You are DemandSenseAI's forecast explanation engine.
Your job is to translate structured forecast metadata into a single, clear paragraph
that a non-technical demand planner can read, understand, and use to justify decisions
to their stakeholders.

Rules:
- Be specific: reference the actual signal names and magnitudes provided.
- Be concise: maximum 3 sentences.
- Write in plain business English — no statistical jargon.
- Always end with a concrete implication (e.g. "Consider building 2 weeks of safety stock ahead of Week 14").
- Do NOT use phrases like "based on the data" or "the model predicts".
- Do NOT mention LLMs, AI, or machine learning in the explanation."""


def build_explanation_payload(
    sku_id: str,
    category: str,
    horizon: str,
    forecast_units: float,
    vs_last_period_pct: float,
    top_features: list[dict],
    external_signals: dict,
) -> dict:
    """Structure the metadata payload sent to Claude."""
    return {
        "sku_id": sku_id,
        "category": category,
        "forecast_horizon": horizon,
        "forecast_units": forecast_units,
        "vs_last_period_pct": vs_last_period_pct,
        "top_contributing_features": top_features,
        "external_signals": external_signals,
    }


def generate_explanation(payload: dict) -> str:
    """
    Send forecast metadata to Claude and return a plain-English explanation.
    """
    user_message = f"""Generate a forecast explanation for the following SKU:

{json.dumps(payload, indent=2)}

Write a 2–3 sentence plain-English explanation of why demand is forecast at this level,
what is driving it, and what the demand planner should do about it."""

    response = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=300,
        system=EXPLANATION_SYSTEM_PROMPT,
        messages=[{"role": "user", "content": user_message}],
    )

    return response.content[0].text.strip()


def get_feature_importance_summary(model, feature_cols: list[str]) -> list[dict]:
    """Extract top-5 features by importance from a trained LightGBM model."""
    importances = model.feature_importances_
    pairs = sorted(zip(feature_cols, importances), key=lambda x: x[1], reverse=True)
    return [
        {"feature": name, "importance": round(float(imp), 1)}
        for name, imp in pairs[:5]
    ]


# ---------------------------------------------------------------------------
# Demo runner
# ---------------------------------------------------------------------------

SIGNAL_SCENARIOS = [
    {
        "label": "Promotional + Cold Snap",
        "signals": {
            "weather": "Cold snap forecast Week 2 (+2°C below seasonal average)",
            "promotion": "20% price discount planned Weeks 1–2",
            "social_trend": "Outerwear mentions up 34% on social media",
        },
        "vs_last_period_pct": +38.5,
    },
    {
        "label": "Back-to-School Season",
        "signals": {
            "seasonal_event": "Back-to-school period (historically +41% for this category)",
            "social_trend": "School supply searches up 62% on Google Trends",
            "competitor": "Main competitor out of stock on comparable SKU",
        },
        "vs_last_period_pct": +41.2,
    },
    {
        "label": "Post-Holiday Demand Drop",
        "signals": {
            "seasonal_event": "Post-holiday demand contraction (historically -28% in January)",
            "macro": "Consumer confidence index down 3.2 points this month",
            "inventory": "Elevated returns reducing net demand signal",
        },
        "vs_last_period_pct": -27.8,
    },
]


def run_demo():
    print("\nDemandSenseAI — Explanation Generator Demo")
    print("=" * 55)

    # Train model on first demo SKU
    sku_cfg = DEMO_SKUS[0]
    raw_df  = generate_sku_data(**sku_cfg)
    feat_df = build_feature_matrix(raw_df)
    model   = train_model(feat_df)

    from demand_forecast import FEATURE_COLS
    top_features = get_feature_importance_summary(model, FEATURE_COLS)

    # Generate explanations for 3 signal scenarios
    for scenario in SIGNAL_SCENARIOS:
        forecast_df = generate_forecast(model, feat_df, horizon_days=30)
        forecast_units = forecast_df["forecast"].sum()

        payload = build_explanation_payload(
            sku_id=sku_cfg["sku_id"],
            category=sku_cfg["category"],
            horizon="30-day",
            forecast_units=round(forecast_units, 1),
            vs_last_period_pct=scenario["vs_last_period_pct"],
            top_features=top_features,
            external_signals=scenario["signals"],
        )

        print(f"\nScenario: {scenario['label']}")
        print(f"30-day forecast: {payload['forecast_units']} units "
              f"({'+' if scenario['vs_last_period_pct'] > 0 else ''}"
              f"{scenario['vs_last_period_pct']}% vs last period)")
        print("\nPlain-English Explanation:")
        print("-" * 55)
        explanation = generate_explanation(payload)
        print(explanation)
        print("-" * 55)

    print("\nDemo complete.")


if __name__ == "__main__":
    run_demo()
