# Project Charter — DemandSenseAI

## Document Control

| Field | Detail |
|-------|--------|
| **Project Name** | DemandSenseAI |
| **Version** | 1.0 |
| **Status** | Draft — Pending Executive Sign-off |
| **Date** | April 2026 |
| **Owner** | AI Product Manager |

---

## 1. Project Overview

**DemandSenseAI** is an enterprise AI platform that generates SKU-level demand forecasts across multi-echelon supply chains, dynamically adjusts safety stock and reorder points in real time, and provides procurement teams with plain-English explanations of forecast drivers — reducing both stockouts and excess inventory simultaneously.

---

## 2. Problem Statement

Mid-market and enterprise retailers and CPG manufacturers lose significant working capital to two simultaneous failures: stockouts that cost sales and erode customer trust, and excess inventory that ties up cash and generates write-offs. Existing solutions are either expensive enterprise APS systems ($300K+ ACV, 12-month implementations) or basic Excel-based forecasting that cannot incorporate external signals. No solution in the mid-market combines forecast accuracy with explainability and fast time-to-value.

---

## 3. Project Goal

Deliver a commercially viable SaaS demand forecasting platform that:
- Reduces customer MAPE by ≥30% vs. their existing forecasting method within 90 days of go-live
- Decreases average inventory holding costs by 18% in Year 1
- Reduces stockout rate by 22% in Year 1
- Onboards any new customer to their first live forecast in ≤5 business days

---

## 4. Scope

### In Scope
- Multi-horizon SKU-level demand forecasting (7-day, 30-day, 90-day)
- External signal ingestion (weather, social trends, promotions, macroeconomic data)
- Automated safety stock recalculation with configurable service-level targeting
- Natural language forecast explanation engine
- Scenario simulation ("what-if" promotions, disruptions)
- ERP integrations: SAP S/4HANA, Oracle NetSuite, Manhattan Associates
- Anomaly detection and alert routing
- Carbon-aware optimization mode

### Out of Scope
- Transportation management (TMS)
- Supplier relationship management
- Direct B2C consumer applications
- Manufacturing production planning (beyond demand-driven replenishment)

---

## 5. Target Audience

| Audience | Role |
|----------|------|
| Mid-market retailers ($50M–$500M revenue) | Primary buyers |
| CPG manufacturers | Primary buyers |
| Supply Chain Directors & Demand Planning Managers | Primary users |
| CFOs & Procurement VPs | Executive buyers |
| ERP system administrators | Technical integration owners |

---

## 6. Success Metrics

| Metric | Target |
|--------|--------|
| MAPE improvement (30-day forecast) | ≥30% vs. customer baseline within 90 days |
| Inventory holding cost reduction | 18% average across pilot customers in Year 1 |
| Stockout rate reduction | 22% across pilot customers in Year 1 |
| Time-to-first-forecast (onboarding) | ≤5 business days |
| PQL conversion rate (free trial → paid) | ≥28% |
| Gross Revenue Retention (12-month) | ≥92% |

---

## 7. Budget

| Category | Allocation |
|----------|------------|
| Personnel (12 months) | $2,000,000 |
| Cloud Infrastructure (Databricks, AWS SageMaker) | $600,000 |
| Third-Party Data Subscriptions | $200,000 |
| ERP Integration Development | $150,000 |
| Sales & Marketing (GTM) | $150,000 |
| **Total** | **$3,100,000** |

---

## 8. Timeline

| Phase | Duration | Months |
|-------|----------|--------|
| Market Research & Technical Architecture | 2 months | 1–2 |
| Core Forecasting Engine & Data Pipeline | 3 months | 3–5 |
| UI/UX & ERP Connector Development | 2 months | 6–7 |
| Closed Beta (3 pilot customers) | 1 month | 8 |
| Model Tuning, Explainability, Scenario Simulation | 2 months | 9–10 |
| GA Readiness, Pricing, Sales Enablement | 1 month | 11 |
| GA Launch + First 10 Customers | 1 month | 12 |

---

## 9. Resources Required

**Personnel**
- 1 AI Product Manager
- 3 ML Engineers (time-series specialists)
- 2 Data Engineers (pipeline/ETL)
- 1 Backend Engineer (API/integrations)
- 1 Frontend Engineer
- 1 UX Designer
- 1 Solutions Engineer (customer onboarding)
- 1 Product Marketing Manager

**Tools & Infrastructure**
- Databricks + Delta Lake
- AWS SageMaker
- dbt (data transformation)
- Apache Kafka (real-time signal ingestion)
- Tableau Embedded (dashboards)
- GitHub Actions CI/CD

**Data**
- Customer historical transaction data (minimum 2 years per SKU)
- Tomorrow.io (weather data subscription)
- Brandwatch (social signals subscription)
- FRED API (macroeconomic indices — free)
- Promotional calendars from customer ERP systems

---

## 10. Governance

| Role | Name | Responsibility |
|------|------|----------------|
| Executive Sponsor | Chief Supply Chain Officer | Market strategy, customer relationships |
| Executive Sponsor | CTO | Technical delivery |
| Budget Authority | CFO | Financial governance, pricing approval |
| Project Owner | AI Product Manager | Day-to-day delivery |

**Product Investment Committee (PIC):** CMO, CTO, CFO convene monthly. PIC holds authority to pause or accelerate investment. Formal go/no-go vote required at Month 8 (post-beta results).

**Go/No-Go Gates:**
- Gate 1 (Month 5): Core forecasting engine achieves ≤18% MAPE on internal benchmark datasets
- Gate 2 (Month 8): Beta customers show ≥20% MAPE improvement vs. their baseline — PIC go/no-go vote
- Gate 3 (Month 11): Onboarding time ≤5 business days validated; all P0 bugs resolved

---

## 11. Key Risks (Summary)

| Risk | Probability | Impact |
|------|-------------|--------|
| Customer historical data too sparse for TFT model | High (fashion/apparel) | High |
| SAP releases competing native AI forecasting module | Medium | High |
| Customer ERP data quality issues corrupt model training | High | High |

---

## 12. Approvals

| Approver | Title | Signature | Date |
|----------|-------|-----------|------|
| | Chief Supply Chain Officer | | |
| | CTO | | |
| | CFO | | |
