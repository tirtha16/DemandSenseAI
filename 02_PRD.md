# Product Requirements Document (PRD) — DemandSenseAI

## Document Control

| Field | Detail |
|-------|--------|
| **Version** | 1.0 |
| **Status** | In Review |
| **Date** | April 2026 |
| **Owner** | AI Product Manager |

---

## 1. Purpose

This PRD defines the functional and non-functional requirements for DemandSenseAI. It serves as the engineering contract and source of truth for all design, development, QA, and integration activities.

---

## 2. Product Vision

> "Every procurement decision backed by a forecast you can understand, trust, and act on — in 5 days, not 5 months."

DemandSenseAI makes enterprise-grade demand intelligence accessible to mid-market companies, with the explainability and speed-to-value that legacy APS systems have never delivered.

---

## 3. User Roles

| Role | Description |
|------|-------------|
| **Demand Planner** | Creates and manages forecasts, reviews AI recommendations, runs scenario simulations |
| **Procurement Manager** | Consumes safety stock recommendations, approves purchase orders triggered by AI reorder alerts |
| **Supply Chain Director** | Reviews portfolio-level performance dashboards, sets service-level targets |
| **ERP Administrator** | Manages data connections, configures integration settings |
| **System Admin** | Manages users, permissions, billing, and organization settings |

---

## 4. Functional Requirements

### 4.1 Data Onboarding
| ID | Requirement |
|----|-------------|
| FR-001 | System shall accept historical transaction data via CSV upload, SFTP, and direct ERP API connection |
| FR-002 | System shall run automated Data Quality Scoring (DQS) on all ingested data and return a score from 0–100 |
| FR-003 | System shall block model training if DQS < 85 and display specific quality issues to the user |
| FR-004 | System shall provide a data issue remediation guide for each flagged quality problem |
| FR-005 | System shall support ingestion of a minimum 2 years of daily transaction history per SKU |

### 4.2 Demand Forecasting
| ID | Requirement |
|----|-------------|
| FR-010 | System shall generate forecasts at SKU-day granularity for three horizons: 7-day, 30-day, 90-day |
| FR-011 | System shall display forecast as a demand curve with 80% and 95% confidence intervals |
| FR-012 | System shall incorporate external signals: weather (Tomorrow.io), social trends (Brandwatch), macroeconomic indices (FRED), promotional calendars |
| FR-013 | System shall use ensemble ML: Temporal Fusion Transformer (TFT) as primary model, LightGBM as fallback for sparse-data SKUs (<500 historical data points) |
| FR-014 | System shall automatically apply LightGBM fallback for SKUs with <500 historical data points without user intervention |
| FR-015 | System shall retrain models automatically when any customer's 7-day rolling MAPE degrades >5% from established baseline |

### 4.3 Explainability
| ID | Requirement |
|----|-------------|
| FR-020 | System shall display the top 3 contributing factors for every forecast in plain English |
| FR-021 | Explanations shall be generated using a structured LLM prompt (Claude claude-sonnet-4-6) that takes TFT attention weights as input |
| FR-022 | Explanations shall be specific and contextual (e.g., "Demand spike driven by Hurricane landfall proximity + competitor stockout signal") not generic |
| FR-023 | System shall display a confidence indicator (High/Medium/Low) alongside every forecast based on model confidence score |

### 4.4 Inventory Optimization
| ID | Requirement |
|----|-------------|
| FR-030 | System shall calculate recommended safety stock levels per SKU based on forecast uncertainty and user-configured service-level target (95%–99.5%) |
| FR-031 | System shall calculate dynamic reorder points per SKU based on lead time (sourced from ERP) and safety stock recommendation |
| FR-032 | System shall alert procurement managers when inventory levels cross the reorder point threshold |
| FR-033 | System shall display the estimated carrying cost impact of current vs. recommended safety stock levels |

### 4.5 Scenario Simulation
| ID | Requirement |
|----|-------------|
| FR-040 | System shall allow users to model promotional events by specifying: SKU(s), discount percentage, date range |
| FR-041 | System shall return projected demand uplift curve with confidence intervals within 12 seconds |
| FR-042 | System shall display recommended safety stock adjustment and estimated incremental inventory cost for each simulation |
| FR-043 | System shall allow users to export simulation results as PDF and CSV |
| FR-044 | System shall allow users to model supply disruption scenarios (e.g., supplier lead time increase by X days) |

### 4.6 ERP Integration
| ID | Requirement |
|----|-------------|
| FR-050 | System shall integrate bidirectionally with SAP S/4HANA via standard BAPI/RFC and OData APIs |
| FR-051 | System shall integrate bidirectionally with Oracle NetSuite via SuiteQL REST API |
| FR-052 | System shall integrate bidirectionally with Manhattan Associates WMS via REST API |
| FR-053 | System shall sync inventory positions, open purchase orders, and lead times from ERP in real time (≤15-minute lag) |
| FR-054 | System shall write reorder recommendations back to ERP as draft purchase orders awaiting approval |

### 4.7 Anomaly Detection
| ID | Requirement |
|----|-------------|
| FR-060 | System shall detect demand anomalies (deviations >2 standard deviations from forecast) and alert the demand planner |
| FR-061 | System shall classify anomaly type: demand spike, demand collapse, data error |
| FR-062 | System shall provide a plain-English explanation of likely anomaly cause |

---

## 5. Non-Functional Requirements

| ID | Category | Requirement |
|----|----------|-------------|
| NFR-001 | Performance | 30-day forecast generation for 10,000 SKUs: p99 latency ≤8 seconds |
| NFR-002 | Performance | Scenario simulation response: ≤12 seconds |
| NFR-003 | Performance | Dashboard load time: ≤3 seconds |
| NFR-004 | Accuracy | 30-day MAPE improvement vs. customer baseline: ≥30% within 90 days |
| NFR-005 | Scalability | Support up to 500M SKU-day forecasts per day across all customers (multi-tenant) |
| NFR-006 | Availability | System uptime: ≥99.5% measured monthly |
| NFR-007 | Security | All customer data encrypted at rest (AES-256) and in transit (TLS 1.3) |
| NFR-008 | Multi-tenancy | Complete data isolation between customer tenants — no cross-tenant data leakage |
| NFR-009 | Onboarding | New customer time-to-first-forecast: ≤5 business days |
| NFR-010 | Explainability | Every forecast must have a plain-English explanation of ≥3 contributing factors |

---

## 6. Data Requirements

| Data Source | Ingestion Method | Refresh Frequency |
|-------------|-----------------|-------------------|
| Customer transaction history | CSV / ERP API | Historical (one-time) + daily incremental |
| Inventory positions | ERP API | Real-time (≤15 min lag) |
| Promotional calendars | ERP API / CSV | Weekly |
| Weather signals | Tomorrow.io API | Daily |
| Social trend indices | Brandwatch API | Daily |
| Macroeconomic indices | FRED API | Weekly |

---

## 7. UI Requirements

- Web-based, responsive (desktop-first, tablet-supported)
- Dashboard must support portfolio views: all SKUs, top-20 at-risk, custom filtered
- Demand planner must be able to drill from portfolio view → category → individual SKU in ≤3 clicks
- All charts interactive (zoom, hover for data points, toggle confidence bands)
- Export: CSV, PDF, and shareable link for every forecast and simulation view

---

## 8. Pricing Constraints (from GTM)

- Product must achieve COGS of ≤$0.00025 per SKU-day forecast to support $0.0008/SKU-day pricing at 68%+ gross margin
- Cloud architecture must scale linearly (no step-function cost jumps) between 1M and 500M SKU-days/day

---

## 9. Release Blockers (P0)

- FR-013 (LightGBM fallback for sparse SKUs) — GA blocked without this
- FR-020/FR-021 (Explainability layer) — GA blocked without this
- NFR-004 (≥30% MAPE improvement) — GA blocked if pilot customers don't hit target
- NFR-008 (Multi-tenant data isolation) — GA blocked without security audit confirmation
