# Risk Assessment & Mitigation Register — DemandSenseAI

## Document Control

| Field | Detail |
|-------|--------|
| **Version** | 1.0 |
| **Total Risks Identified** | 26 |
| **Review Cadence** | Monthly (full team) + Weekly (watch list items) |
| **Date** | April 2026 |

---

## Risk Scoring Matrix

| Score | Probability | Impact |
|-------|-------------|--------|
| 1 | Rare (<5%) | Negligible |
| 2 | Unlikely (5–20%) | Minor |
| 3 | Possible (20–50%) | Moderate |
| 4 | Likely (50–80%) | Major |
| 5 | Almost Certain (>80%) | Critical |

**Risk Score = Probability × Impact**  
**Escalation threshold: Score ≥12 → PIC notification required within 48 hours**

---

## Watch List (Score ≥ 12)

### R-03 — ML Performance: Sparse Customer Data

| Field | Detail |
|-------|--------|
| **Category** | Machine Learning |
| **Description** | Pilot customers' historical transaction data is too sparse (<18 months, high SKU churn, particularly fashion/apparel) for the TFT model to achieve target MAPE improvement at Gate 2 |
| **Probability** | 4 — Likely (for fashion/apparel segments) |
| **Impact** | 4 — Major |
| **Risk Score** | 16 |
| **DRI** | ML Lead Engineer |
| **Status** | Active — Mitigation in Progress |

**Mitigation:**
1. Pre-screen all pilot customers during Month 7 for data sufficiency — minimum 500 historical data points per SKU required for TFT eligibility
2. Build LightGBM fallback model in parallel from Month 4, optimized for sparse data using category-level priors
3. Document minimum data requirements in the Customer Onboarding Playbook and embed in the DQS module (FR-003/FR-014)
4. "Cold start" handling built into PRD Section 4.2 using category-level Bayesian priors when SKU history is insufficient
5. Set customer expectations during sales process: MAPE improvement guarantee does not apply to portfolios with >50% SKUs having <500 data points

**Contingency:** If a pilot customer's portfolio fails Gate 2 MAPE target due to sparse data, offer a 90-day extension with intensive data enrichment support and model tuning. If second measurement still fails, document as a product boundary and update ICP criteria to exclude portfolios with <12 months of history.

---

### R-14 — Competitive: SAP Native AI Forecasting

| Field | Detail |
|-------|--------|
| **Category** | Competitive |
| **Description** | SAP releases a native AI forecasting module in S/4HANA RISE before DemandSenseAI reaches GA, undermining the ERP integration partnership rationale and mid-market positioning |
| **Probability** | 3 — Possible |
| **Impact** | 4 — Major |
| **Risk Score** | 12 |
| **DRI** | AI Product Manager |
| **Status** | Active — Monitoring |

**Mitigation:**
1. Accelerate SAP marketplace listing to Month 10 (2 months pre-GA) to establish presence before any SAP native module launches
2. Differentiate explicitly on multi-ERP neutrality (SAP + NetSuite + Manhattan) — customers on mixed or non-SAP stacks represent ~55% of ICP
3. Differentiate on external signal richness: SAP's closed ecosystem cannot natively ingest weather, social, and macroeconomic signals at the depth DemandSenseAI provides
4. Build GTM messaging that positions SAP IBP as the competitor for $1B+ enterprises, framing DemandSenseAI as the purpose-built mid-market solution
5. Monitor SAP SAPPHIRE, TechEd, and quarterly earnings calls for product roadmap signals (PM responsible, monthly)

**Contingency:** If SAP announces a direct mid-market competing product, pivot primary ICP to Oracle NetSuite and Microsoft Dynamics customers. Re-orient SAP partnership from distribution channel to "best-together" integration story.

---

### R-19 — Data Quality: Customer ERP Data Errors

| Field | Detail |
|-------|--------|
| **Category** | Data Quality |
| **Description** | Customer ERP data contains systematic errors (negative inventory values, duplicate transactions, date gaps) that corrupt the feature engineering pipeline and produce nonsensical forecasts during beta — destroying customer confidence in the product |
| **Probability** | 5 — Almost Certain (observed in 100% of customer discovery data audits) |
| **Impact** | 3 — Moderate |
| **Risk Score** | 15 |
| **DRI** | Data Engineering Lead |
| **Status** | Active — Mitigation Built |

**Mitigation:**
1. Data Quality Scoring (DQS) module built as a mandatory gate before any data reaches the training pipeline — blocks training if DQS <85
2. DQS report itemizes every data issue with a specific remediation guide, enabling customers to fix their ERP data before resubmitting
3. Solutions Engineer runs a structured 2-hour data audit with customer IT team on Day 1 of onboarding
4. Minimum DQS threshold of 85% established as beta eligibility criterion — customers below threshold receive a "Data Preparation Sprint" before beta access is granted
5. Synthetic data augmentation available for known gap types (e.g., holiday closures creating artificial zero-demand days)

---

## Full Risk Register

| ID | Risk | Category | P | I | Score | DRI | Status |
|----|------|----------|---|---|-------|-----|--------|
| R-01 | External data vendor API outage (Tomorrow.io, Brandwatch) disrupts signal ingestion | Technical | 3 | 2 | 6 | Data Engineer | Accepted |
| R-02 | Databricks cost overrun due to underestimated compute requirements | Financial | 3 | 3 | 9 | DevSecOps | Monitoring |
| R-03 | Sparse customer data prevents TFT model from hitting MAPE target | ML | 4 | 4 | 16 | ML Lead | Watch List |
| R-04 | LightGBM fallback model underperforms even on sparse data | ML | 2 | 4 | 8 | ML Lead | Monitoring |
| R-05 | Kafka real-time ingestion pipeline latency exceeds 15-minute SLA | Performance | 2 | 3 | 6 | Data Engineer | Accepted |
| R-06 | Claude claude-sonnet-4-6 API cost for explainability layer exceeds COGS model | Financial | 2 | 2 | 4 | PM | Accepted |
| R-07 | SAP BAPI/RFC API deprecation breaks integration post-launch | Technical | 2 | 3 | 6 | Backend Engineer | Monitoring |
| R-08 | Oracle NetSuite API rate limits block real-time inventory sync | Technical | 3 | 3 | 9 | Backend Engineer | Monitoring |
| R-09 | Pilot customer churns during beta due to slow onboarding | Commercial | 2 | 3 | 6 | Solutions Engineer | Accepted |
| R-10 | Multi-tenant data isolation breach (cross-customer data leakage) | Security | 1 | 5 | 5 | DevSecOps | Accepted |
| R-11 | Explainability layer generates generic/unhelpful explanations | Product | 3 | 3 | 9 | ML Lead + PM | Monitoring |
| R-12 | Scenario simulation latency exceeds 12-second SLA for large portfolios | Performance | 3 | 2 | 6 | ML Engineer | Monitoring |
| R-13 | MAPE improvement <20% at Gate 2 — PIC declines go/no-go | Commercial | 2 | 5 | 10 | PM + ML Lead | Monitoring |
| R-14 | SAP releases competing native AI forecasting module | Competitive | 3 | 4 | 12 | PM | Watch List |
| R-15 | Key ML engineer (TFT specialist) departs mid-project | Personnel | 2 | 4 | 8 | PM | Monitoring |
| R-16 | Free trial abuse (competitors signing up to reverse-engineer product) | Commercial | 2 | 2 | 4 | PM | Accepted |
| R-17 | GDPR compliance gap for EU-based customers' personal data in forecasts | Compliance | 2 | 3 | 6 | Compliance | Monitoring |
| R-18 | Pricing model generates negative gross margin at <$0.00025/SKU-day COGS | Financial | 3 | 4 | 12 | PM + CFO | Watch List |
| R-19 | Customer ERP data quality issues corrupt model training | Data Quality | 5 | 3 | 15 | Data Eng Lead | Watch List |
| R-20 | Tableau Embedded licensing cost increase | Financial | 1 | 2 | 2 | PM | Accepted |
| R-21 | Customer procurement cycles extend GA timeline for first 10 customers | Commercial | 3 | 2 | 6 | PM + Sales | Monitoring |
| R-22 | Model retraining pipeline triggers too frequently, causing instability | Technical | 2 | 3 | 6 | ML Lead | Accepted |
| R-23 | Carbon-aware optimization mode increases compute costs beyond model | Financial | 2 | 2 | 4 | DevSecOps | Accepted |
| R-24 | Beta customer requests scope-expanding custom features | Scope | 4 | 2 | 8 | PM | Monitoring |
| R-25 | SAP marketplace listing rejected or delayed by SAP review process | Commercial | 2 | 2 | 4 | PM | Accepted |
| R-26 | Forecast accuracy decreases during black swan demand events (COVID-like) | ML | 2 | 3 | 6 | ML Lead | Accepted |

---

## Escalation Log

| Date | Risk ID | Issue | Action Taken | Resolved |
|------|---------|-------|--------------|----------|
| — | — | — | — | — |

*To be maintained throughout the project lifecycle.*
