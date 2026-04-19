# Product Roadmap — DemandSenseAI

## Document Control

| Field | Detail |
|-------|--------|
| **Version** | 1.0 |
| **Timeline** | 12 Months |
| **Start Date** | May 2026 |
| **GA Target** | April 2027 |

---

## Strategic Objectives (OKRs)

### Q3 2026 (Months 1–5)
- **O:** Build a production-grade forecasting engine validated on internal benchmarks
  - KR1: Core forecasting engine achieves ≤18% MAPE on 3 internal benchmark datasets by Month 5
  - KR2: Data Quality Scoring module operational by Month 4
  - KR3: SAP S/4HANA integration (read) complete by Month 5

### Q4 2026 (Months 6–8)
- **O:** Validate product-market fit with real customer data in closed beta
  - KR1: 3 pilot customers onboarded into closed beta (2 retail, 1 CPG) by Month 8
  - KR2: Beta customers' 30-day MAPE improves ≥20% vs. baseline — PIC go/no-go vote passed
  - KR3: Average customer onboarding time ≤5 business days in beta

### Q1 2027 (Months 9–11)
- **O:** Ship a differentiated, commercially ready product
  - KR1: Explainability layer generating specific, validated explanations for 100% of forecasts by Month 10
  - KR2: Scenario simulation supporting promotional and supply disruption models by Month 10
  - KR3: SAP marketplace listing live by Month 10
  - KR4: GA readiness checklist 100% complete by Month 11

### Q2 2027 (Month 12)
- **O:** Achieve commercial launch and first revenue milestone
  - KR1: 10 paying customers contracted within first 30 days of GA
  - KR2: PQL conversion rate from free trial ≥28%
  - KR3: Zero P0 production incidents in first 30 days of GA

---

## Phase 1: Market Research & Technical Architecture (Months 1–2)

| Milestone | Owner | Due |
|-----------|-------|-----|
| 14 customer discovery interviews complete | PM + UX Designer | Month 1, Week 2 |
| Competitive analysis (o9, Blue Yonder, Kinaxis, SAP IBP) | PM | Month 1, Week 3 |
| ICP definition and willingness-to-pay analysis | PM | Month 1, Week 4 |
| Technical architecture document finalized | ML Lead + Data Engineers | Month 2, Week 2 |
| Data vendor contracts signed (Tomorrow.io, Brandwatch) | PM + Legal | Month 2, Week 3 |
| Delta Lake medallion architecture designed | Data Engineering Lead | Month 2, Week 4 |
| **Gate 0: Charter approved, architecture signed off** | All Sponsors | Month 2, Week 4 |

---

## Phase 2: Core Forecasting Engine & Data Pipeline (Months 3–5)

| Milestone | Owner | Due |
|-----------|-------|-----|
| Bronze/Silver/Gold Delta Lake layers operational | Data Engineer | Month 3, Week 3 |
| External signal ingestion pipeline live (weather, social, FRED) | Data Engineer | Month 4, Week 1 |
| Data Quality Scoring (DQS) module complete | Data Engineer | Month 4, Week 2 |
| TFT model v1 trained on internal benchmark dataset | ML Engineer | Month 4, Week 4 |
| LightGBM fallback model built (sparse SKU support) | ML Engineer | Month 5, Week 1 |
| SAP S/4HANA read integration complete | Backend Engineer | Month 5, Week 2 |
| API data contract finalized (enables ERP write-back in Phase 3) | Backend Engineer | Month 5, Week 3 |
| **Gate 1: ≤18% MAPE on 3 internal benchmark datasets** | ML Lead | Month 5, Week 4 |

> **Gate 1 Failure Plan:** If MAPE target is missed, activate 2-week remediation sprint focusing on feature engineering improvements (additional lag features, Fourier seasonality encoding). If MAPE remains >20% after remediation, escalate to PIC with revised timeline and architectural options.

---

## Phase 3: UI/UX & ERP Connector Development (Months 6–7)

| Milestone | Owner | Due |
|-----------|-------|-----|
| Demand planner dashboard v1 deployed to staging | Frontend Engineer | Month 6, Week 2 |
| Portfolio view, SKU drilldown, forecast charts complete | Frontend Engineer | Month 6, Week 3 |
| Inventory optimization recommendations UI complete | Frontend Engineer | Month 7, Week 1 |
| SAP S/4HANA write-back (draft PO creation) complete | Backend Engineer | Month 7, Week 2 |
| Oracle NetSuite integration (read + write) complete | Backend Engineer | Month 7, Week 3 |
| Carbon-aware optimization mode UI complete | Frontend Engineer | Month 7, Week 4 |
| User acceptance testing (UAT) with internal team | PM + QA | Month 7, Week 4 |

---

## Phase 4: Closed Beta (Month 8)

| Milestone | Owner | Due |
|-----------|-------|-----|
| Pilot Customer A onboarded (fashion retailer) | Solutions Engineer | Month 8, Week 1 |
| Pilot Customer B onboarded (grocery chain) | Solutions Engineer | Month 8, Week 2 |
| Pilot Customer C onboarded (CPG manufacturer) | Solutions Engineer | Month 8, Week 2 |
| 30-day MAPE baseline measurement for all 3 customers | ML Engineer | Month 8, Week 1 |
| Weekly beta feedback calls with all 3 customers | PM | Month 8, ongoing |
| P0 bug triage and hotfix sprints | Full engineering team | Month 8, ongoing |
| **Gate 2: ≥20% MAPE improvement — PIC go/no-go vote** | PM + PIC | Month 8, Week 4 |

---

## Phase 5: Model Tuning, Explainability & Scenario Simulation (Months 9–10)

| Milestone | Owner | Due |
|-----------|-------|-----|
| TFT attention weight extraction pipeline complete | ML Engineer | Month 9, Week 2 |
| Claude claude-sonnet-4-6 explainability integration complete | ML Engineer + Backend | Month 9, Week 3 |
| Explainability validated by beta customers (>80% "meaningful" rating) | PM + Solutions Eng | Month 9, Week 4 |
| Promotional scenario simulation complete | ML Engineer + Frontend | Month 10, Week 1 |
| Supply disruption scenario simulation complete | ML Engineer + Frontend | Month 10, Week 2 |
| Anomaly detection and alerting system complete | ML Engineer + Backend | Month 10, Week 3 |
| SAP marketplace listing submitted | PM + Marketing | Month 10, Week 3 |

---

## Phase 6: GA Readiness & Launch (Months 11–12)

| Milestone | Owner | Due |
|-----------|-------|-----|
| Security penetration test complete (zero critical findings) | DevSecOps | Month 11, Week 1 |
| Multi-tenant data isolation audit complete | DevSecOps | Month 11, Week 1 |
| Customer Onboarding Playbook finalized and Solutions Eng trained | PM + Solutions Eng | Month 11, Week 2 |
| Pricing finalized and billing system configured | PM + CFO | Month 11, Week 2 |
| Sales deck, ROI calculator, and case studies published | Product Marketing | Month 11, Week 3 |
| Free trial environment configured and tested | Backend + DevSecOps | Month 11, Week 3 |
| **Gate 3: All P0 bugs resolved; onboarding time ≤5 days confirmed** | PM | Month 11, Week 4 |
| GA launch event (webinar + SAP marketplace listing live) | Marketing | Month 12, Week 1 |
| First 10 paying customers contracted | Sales + PM | Month 12, Week 4 |

---

## Feature Prioritization (RICE Summary)

| Feature | Reach | Impact | Confidence | Effort | RICE Score |
|---------|-------|--------|------------|--------|------------|
| TFT 30-day forecast | 10 | 3 | 90% | 5 | 5.4 |
| LightGBM sparse fallback | 7 | 3 | 95% | 2 | 9.98 |
| Explainability layer | 9 | 3 | 80% | 3 | 7.2 |
| Data Quality Scoring | 8 | 3 | 95% | 2 | 11.4 |
| Safety stock optimization | 8 | 3 | 85% | 3 | 6.8 |
| SAP integration | 9 | 2 | 85% | 5 | 3.06 |
| Promotional scenario sim | 7 | 3 | 80% | 4 | 4.2 |
| Carbon-aware optimization | 4 | 2 | 70% | 3 | 1.87 |

---

## Dependency Map

```
[DQS Module] ──────────────────────────────────────────────► [Customer Onboarding]
                                                                        │
[TFT Model] ──► [Attention Weights] ──► [Explainability Layer]        │
     │                                                                  │
[LightGBM Fallback] ────────────────────────────────────────────────► [Gate 1]
     
[API Data Contract] ──► [SAP Write Integration] ──► [Draft PO Feature]

[Beta MAPE Baseline] ──► [Gate 2 Measurement] ──► [PIC Go/No-Go]

[Security Audit] ──────────────────────────────────────────► [Gate 3] ──► [GA]
```
