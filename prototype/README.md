# DemandSenseAI — Working Prototype

A functional Python prototype that generates SKU-level demand forecasts using LightGBM,
fetches macroeconomic signals from the FRED API, and produces plain-English forecast
explanations using the Claude API.

---

## Files

| File | What it does |
|------|-------------|
| `demand_forecast.py` | LightGBM forecasting engine — synthetic data generation, feature engineering, model training, evaluation |
| `explanation_generator.py` | Claude API integration — converts forecast metadata into plain-English explanations |
| `external_signals.py` | FRED API integration — fetches live macro indicators (consumer sentiment, retail sales, CPI) |
| `requirements.txt` | Python dependencies |

---

## Setup

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Set API keys
export ANTHROPIC_API_KEY="your_key_here"
export FRED_API_KEY="your_fred_key_here"   # optional — runs in mock mode without it
```

- Anthropic API key: [console.anthropic.com](https://console.anthropic.com)
- FRED API key (free): [fred.stlouisfed.org/docs/api/api_key.html](https://fred.stlouisfed.org/docs/api/api_key.html)

---

## Run — Forecasting Engine

```bash
python demand_forecast.py
```

Trains a LightGBM model on 2 years of synthetic retail data across 4 SKUs and prints
7-day forecasts with 80% and 95% confidence intervals.

**Sample output:**
```
DemandSenseAI — Forecasting Engine Demo
=======================================================
SKU: SKU-001  |  Category: Electronics
  Model MAPE        : 11.3%
  Naive MAPE        : 18.7%
  MAPE Improvement  : 39.6%

  30-Day Forecast (first 7 days):
  Date            Forecast          80% CI               95% CI
  ----------------------------------------------------------------
  2026-04-21         162.4   [118.1 – 206.7]    [87.3 – 237.5]
```

---

## Run — Explanation Generator (requires ANTHROPIC_API_KEY)

```bash
python explanation_generator.py
```

Runs 3 signal scenarios (promotional event, back-to-school, post-holiday drop)
and generates a plain-English explanation for each using Claude.

**Sample output:**
```
Scenario: Promotional + Cold Snap
30-day forecast: 4,872 units (+38.5% vs last period)

Plain-English Explanation:
-------------------------------------------------------
Demand is forecast 38% above last period, driven primarily by the planned 20%
promotional discount in Weeks 1–2, which historically lifts this category by 30–40%.
The forecast cold snap arriving in Week 2 is amplifying outerwear intent, supported
by a 34% spike in outerwear social mentions. Build an additional 2 weeks of safety
stock before Week 1 to avoid a mid-promotion stockout.
-------------------------------------------------------
```

---

## Run — External Signals (FRED API)

```bash
python external_signals.py
```

Fetches or simulates 5 macroeconomic indicators and prints current values with
month-over-month percentage changes. Runs in mock mode if no FRED API key is set.

---

## How the Pipeline Works

```
Synthetic / ERP Data
        │
        ▼
Feature Engineering ──► Lag features, rolling stats, Fourier seasonality
        │
        ▼
LightGBM Model ──► Point forecast + confidence intervals
        │
        ├── Feature importances ──► Top-5 contributing factors
        │
        ▼
Claude claude-sonnet-4-6 API ──► Plain-English explanation paragraph
        │
        ▼
FRED Macro Signals ──► Consumer sentiment, retail sales, CPI enrichment
```

---

## Tech Stack

- **ML Model:** LightGBM (gradient boosted decision trees)
- **LLM:** Claude claude-sonnet-4-6 (Anthropic) — explanation generation
- **External Data:** FRED API (US Federal Reserve Economic Data)
- **Language:** Python 3.10+
