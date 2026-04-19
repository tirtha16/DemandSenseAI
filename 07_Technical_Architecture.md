# Technical Architecture Document — DemandSenseAI

## Document Control

| Field | Detail |
|-------|--------|
| **Version** | 1.0 |
| **Status** | Draft — Pending Engineering Review |
| **Date** | April 2026 |
| **Authors** | ML Lead Engineer, Data Engineering Lead, DevSecOps Engineer |

---

## 1. System Overview

DemandSenseAI is a multi-tenant SaaS platform built on a cloud-native data lakehouse architecture. The system ingests customer ERP data and external signals, runs ensemble ML forecasting models, and delivers actionable predictions with plain-English explanations through a web-based demand planning UI.

### High-Level Architecture

```
┌─────────────────────────────────────────────────────────────────────┐
│                        INGESTION LAYER                              │
│  ERP Connectors  │  External Signals  │  CSV Upload  │  SFTP       │
│  (SAP, NetSuite, │  (Weather, Social, │              │             │
│  Manhattan)      │   Macro, Promo)    │              │             │
└──────────────────┴────────────────────┴──────────────┴─────────────┘
                                │
                          Apache Kafka
                    (real-time event streaming)
                                │
┌─────────────────────────────────────────────────────────────────────┐
│                      DATA PLATFORM (Databricks)                     │
│                                                                     │
│  Bronze Layer          Silver Layer          Gold Layer             │
│  (Raw, encrypted)  ──► (Normalized, DQS) ──► (Feature-engineered)  │
│                         dbt transforms        ML training-ready     │
└─────────────────────────────────────────────────────────────────────┘
                                │
┌─────────────────────────────────────────────────────────────────────┐
│                         ML PLATFORM (AWS SageMaker)                 │
│                                                                     │
│  TFT Ensemble Model    │  LightGBM Fallback   │  Retraining        │
│  (primary forecasting) │  (sparse SKUs)       │  Pipeline          │
│                        │                      │  (MLflow tracking) │
└────────────────────────┴──────────────────────┴────────────────────┘
                                │
┌─────────────────────────────────────────────────────────────────────┐
│                    EXPLAINABILITY & SERVING LAYER                   │
│                                                                     │
│  TFT Attention Weights  │  Claude claude-sonnet-4-6 API  │  Forecast  │
│  (contributing factors) │  (NL explanation gen) │  Serving API    │
└─────────────────────────┴───────────────────────┴─────────────────┘
                                │
┌─────────────────────────────────────────────────────────────────────┐
│                          APPLICATION LAYER                          │
│                                                                     │
│  Demand Planner Dashboard  │  Scenario Simulation  │  Admin UI     │
│  (Tableau Embedded)        │  Engine               │               │
└────────────────────────────┴───────────────────────┴───────────────┘
```

---

## 2. Data Platform Design

### 2.1 Delta Lake Medallion Architecture

**Bronze Layer — Raw Ingestion**
- All customer data lands here first, encrypted at rest (AES-256)
- No transformation applied — maintains exact fidelity of source data for debugging
- Partitioned by: customer_id, source_system, ingestion_date
- Access restricted to: Data Engineering team + Compliance
- Retention: 3 years

**Silver Layer — Normalized & Quality-Scored**
- dbt transformations applied: standardize date formats, resolve duplicate SKUs, impute gap dates with zero-demand flags
- Data Quality Scoring runs on every Silver layer write:
  - Duplicate detection: identify duplicate transaction IDs
  - Negative value detection: flag negative inventory quantities
  - Date gap analysis: flag SKU-weeks with 0 transactions (potential missing data)
  - SKU churn rate calculation
- DQS output stored as metadata alongside Silver records
- Partitioned by: customer_id, category_id, date
- Access: Data Engineering + ML Engineering

**Gold Layer — Feature-Engineered Training Data**
- Feature engineering pipeline produces model-ready features per SKU-day:
  - Lag features: 7-day, 14-day, 28-day, 90-day rolling demand
  - Seasonality: Fourier-encoded weekly, monthly, annual cycles
  - External signals: weather anomaly score, social trend index, macro index, promo flag
  - SKU attributes: category, subcategory, price tier, lifecycle stage
- No direct PHI/PII (all customer-identifying data tokenized at Silver layer)
- Partitioned by: customer_id, model_run_date
- Access: ML Engineering only

### 2.2 Real-Time Signal Ingestion (Apache Kafka)

- **Topics:** `customer_transactions`, `inventory_positions`, `weather_signals`, `social_signals`, `macro_signals`, `promo_calendars`
- **Producers:** ERP connectors, external data vendor webhooks
- **Consumers:** Delta Lake Bronze ingestion jobs (micro-batch, 5-minute windows)
- **Retention:** 7 days on Kafka (data persisted to Delta Lake)
- **SLA:** End-to-end latency Bronze layer → Silver layer: ≤15 minutes

---

## 3. ML Model Architecture

### 3.1 Primary Model: Temporal Fusion Transformer (TFT)

**Why TFT:**
- State-of-the-art performance on multi-horizon time-series forecasting benchmarks
- Built-in multi-head attention mechanism produces attention weights that are directly interpretable as contributing factors (enables the explainability requirement without a secondary explainability model)
- Handles multiple time horizons (7/30/90 days) in a single model pass
- Natively supports static covariates (SKU attributes) and time-varying inputs (external signals)

**Architecture:**
- Input: 90-day lookback window per SKU, all Gold layer features
- Output: Point forecast + quantile estimates (10th, 50th, 90th percentiles) for 7, 30, and 90-day horizons
- Training: Customer-specific fine-tuning on top of a global base model pre-trained on aggregate anonymized data
- Inference: SageMaker real-time endpoint, auto-scaling (min: 2 instances, max: 20)

**Performance Targets:**
- 30-day MAPE: ≤15% on internal benchmark datasets at Gate 1
- p99 inference latency (10,000 SKUs): ≤8 seconds

### 3.2 Fallback Model: LightGBM Ensemble

**When activated:** Any SKU with <500 historical transaction data points (FR-014)

**Architecture:**
- Gradient boosted decision tree ensemble (5 models, majority vote)
- Features: Reduced feature set (no deep temporal patterns) — seasonality dummies, category priors, available lag features
- Category-level priors: Hierarchical Bayesian priors initialized from category-level aggregate demand (provides sensible forecasts for new SKUs with no history)

**Handoff logic:** The serving layer automatically routes each SKU to TFT or LightGBM based on data sufficiency check at inference time. No user configuration required.

### 3.3 MLOps Pipeline

**Model Training:**
- Triggered on: new customer onboarding (initial training), scheduled weekly retraining, or automatic trigger (7-day rolling MAPE degrades >5% from baseline)
- Orchestration: Apache Airflow on Databricks
- Experiment tracking: MLflow (all hyperparameters, metrics, artifacts logged)
- Model registry: MLflow Model Registry with Staging → Production promotion workflow

**Model Promotion (Human-in-the-Loop):**
1. Automated retraining job completes → new model version registered in MLflow Staging
2. Automated evaluation: new model MAPE vs. current production model on last 30 days of customer data
3. If new model MAPE improves ≥2%: ML Engineer receives Slack notification with evaluation report
4. ML Engineer reviews and approves/rejects promotion to production
5. Blue-green deployment: production traffic gradually shifted to new model version (10% → 50% → 100% over 24 hours)

---

## 4. Explainability Layer

### 4.1 Design Decision

Three approaches were evaluated:
1. TFT attention weight extraction → direct model interpretability
2. SHAP values on LightGBM ensemble → post-hoc interpretability
3. Secondary LLM prompt (Claude claude-sonnet-4-6) → natural language generation from structured inputs

**Decision:** Hybrid approach — extract TFT attention weights to identify top 3 contributing feature categories, then pass structured metadata to Claude claude-sonnet-4-6 via a prompt template to generate plain-English explanations.

**Rationale:** Attention weights are fast and model-native (no latency overhead). Claude claude-sonnet-4-6 converts structured feature attribution data into genuinely readable language that demand planners without ML backgrounds can understand and trust.

### 4.2 Explainability Pipeline

```
TFT Inference
    │
    ├── Attention weights extracted → Top 3 features identified
    │   (e.g., promo_flag: 0.42, weather_anomaly: 0.31, social_trend: 0.18)
    │
    └── Structured payload sent to Claude claude-sonnet-4-6 API:
        {
          "sku": "Women's Down Jacket - Navy M",
          "forecast_horizon": "30-day",
          "predicted_units": 847,
          "top_features": [
            {"name": "promotional_discount", "weight": 0.42, "value": "20% off"},
            {"name": "weather_anomaly", "weight": 0.31, "value": "coldsnap_forecast_week2"},
            {"name": "social_trend_index", "weight": 0.18, "value": "+34% outerwear mentions"}
          ]
        }
        
Claude claude-sonnet-4-6 returns:
"Demand forecast elevated by 34% above baseline, driven primarily by a planned 
20% promotional discount in Weeks 1–2, amplified by a forecast cold snap in 
Week 2 driving seasonal outerwear demand, and supported by a 34% increase in 
outerwear social mentions over the past 7 days."
```

**Cost estimate:** ~$0.0001 per explanation at Claude claude-sonnet-4-6 pricing — negligible at scale.
**Latency:** ~400ms additional per forecast request (parallel to TFT inference, not sequential).

---

## 5. Multi-Tenancy & Security

### 5.1 Data Isolation
- Each customer's data stored in isolated Delta Lake storage paths: `s3://demandsenseai-prod/customers/{customer_id}/`
- Tenant-scoped encryption keys (AWS KMS per-customer key)
- All SQL queries in the serving layer enforce customer_id predicate pushdown — a query cannot return data from a different tenant's partition
- Quarterly multi-tenant penetration test required pre-GA and annually thereafter

### 5.2 Access Controls
- RBAC at application layer (Admin / Supply Chain Director / Demand Planner / Read-Only)
- All API requests authenticated via JWT with customer_id claim — server validates claim matches requested resource
- Admin users cannot access other customers' data (verified by automated integration tests in CI/CD pipeline)

### 5.3 Compliance
- SOC 2 Type II audit initiated at GA (Month 12)
- GDPR: EU customer data stored in AWS EU-West-1 region; data subject request workflow built into Admin UI
- All data encrypted at rest (AES-256) and in transit (TLS 1.3)

---

## 6. Infrastructure & Cost Model

### 6.1 Cloud Cost Model (per 1M SKU-days/day)

| Component | Cost/1M SKU-days |
|-----------|-----------------|
| Databricks compute (Delta Lake processing) | $0.08 |
| AWS SageMaker inference (TFT endpoint) | $0.09 |
| Claude claude-sonnet-4-6 API (explainability) | $0.10 |
| Kafka streaming | $0.02 |
| S3 storage | $0.01 |
| **Total COGS** | **$0.30 per 1M SKU-days = $0.00030/SKU-day** |

*Note: Target COGS is $0.00025/SKU-day. Achieving this requires SageMaker reserved instance pricing (35% discount at 12-month commitment) and Databricks committed use discount (20% at annual contract). Both discounts are contracted at GA.*

### 6.2 Scalability
- SageMaker endpoint auto-scales based on queue depth: handles 1M to 500M SKU-days/day with no architectural changes
- Databricks cluster auto-scales between 4 and 200 worker nodes
- No step-function cost jumps between pricing tiers — cost scales linearly with usage

---

## 7. API Specification (Summary)

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/v1/forecasts/{sku_id}` | GET | Retrieve forecast for a single SKU |
| `/v1/forecasts/batch` | POST | Request batch forecast for up to 10,000 SKUs |
| `/v1/inventory/safety-stock` | GET | Retrieve safety stock recommendations |
| `/v1/simulations/promotion` | POST | Run promotional scenario simulation |
| `/v1/simulations/disruption` | POST | Run supply disruption scenario simulation |
| `/v1/alerts` | GET | Retrieve active demand anomaly alerts |
| `/v1/data/upload` | POST | Upload CSV transaction data |
| `/v1/data/quality-score` | GET | Retrieve Data Quality Score for uploaded data |
| `/v1/erp/connect` | POST | Configure ERP integration credentials |
| `/v1/erp/sync-status` | GET | Check ERP sync health and last sync timestamp |

All endpoints: REST, JSON, JWT authentication, versioned (`/v1/`), rate-limited (1,000 requests/minute per customer).
