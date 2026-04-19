# User Stories & Acceptance Criteria — DemandSenseAI

## Document Control

| Field | Detail |
|-------|--------|
| **Version** | 1.0 |
| **Total Stories** | 104 across 7 epics |
| **Date** | April 2026 |

---

## Epic Overview

| Epic | Name | Story Count |
|------|------|-------------|
| EP-01 | Data Onboarding | 14 |
| EP-02 | Forecast Generation | 18 |
| EP-03 | Inventory Optimization | 16 |
| EP-04 | Alerts & Anomalies | 12 |
| EP-05 | Scenario Simulation | 14 |
| EP-06 | ERP Integration | 16 |
| EP-07 | Admin & Settings | 14 |

---

## EP-01: Data Onboarding

### DO-001
**As a** Solutions Engineer onboarding a new customer,  
**I want** the system to automatically score the quality of uploaded transaction data,  
**So that** I can identify and resolve data issues before they corrupt the model.

**Acceptance Criteria:**
- Given a CSV or ERP data extract is uploaded, When processing completes, Then the system must return a Data Quality Score (0–100) within 5 minutes
- Then the report must itemize: duplicate transaction count, negative inventory values count, date gap frequency, SKU churn rate (new/discontinued SKUs per month)
- Given DQS < 85, Then the system must block model training and display a remediation guide for each flagged issue
- Given DQS ≥ 85, Then the system must automatically proceed to the feature engineering pipeline

**Priority:** P0 | **Estimate:** 8 pts

---

### DO-003
**As a** Demand Planner,  
**I want to** connect my SAP S/4HANA system directly without exporting CSVs,  
**So that** my forecast data stays current without manual file management.

**Acceptance Criteria:**
- Given a user enters SAP connection credentials and system ID, When the connection test is initiated, Then the system must return a connection status (success/failure) within 30 seconds
- Given a successful connection, Then the system must automatically pull: sales orders (2 years), stock levels, open purchase orders, lead times
- Given the connection is established, Then incremental daily sync must execute automatically at 2am local timezone

**Priority:** P0 | **Estimate:** 13 pts

---

## EP-02: Forecast Generation

### FG-001
**As a** Demand Planner,  
**I want to** see a 30-day demand forecast for any SKU with confidence intervals,  
**So that** I can make informed replenishment decisions with an understanding of forecast uncertainty.

**Acceptance Criteria:**
- Given a user selects a SKU, When the forecast view loads, Then the system must display: demand curve for 7, 30, and 90-day horizons; 80% and 95% confidence interval bands; historical actuals for comparison
- Then all three horizon forecasts must load within 8 seconds
- Then the user must be able to toggle confidence band display on/off

**Priority:** P0 | **Estimate:** 13 pts

---

### FG-005
**As a** Demand Planner,  
**I want to** see a plain-English explanation of why the forecast is what it is,  
**So that** I can validate the AI's reasoning and defend the forecast to my stakeholders.

**Acceptance Criteria:**
- Given a forecast is displayed, Then a "Why this forecast?" panel must appear showing the top 3 contributing factors in plain English
- Examples of valid explanations: "Demand spike driven by Hurricane Ian landfall proximity + competitor stockout signal detected on social media"; "Seasonal back-to-school uplift (historically +34% in this category) + active promotional event"
- Given the explanation is generated, Then it must reference specific signal names, not generic phrases like "market conditions"
- Then the panel must include a "Learn more" link expanding each contributing factor with its data source and magnitude

**Priority:** P0 | **Estimate:** 8 pts

---

### FG-009
**As a** Demand Planner managing a fashion apparel portfolio,  
**I want** the system to automatically use the right model for high-SKU-churn categories,  
**So that** new SKUs without long history still get reasonable forecasts.

**Acceptance Criteria:**
- Given a SKU has fewer than 500 historical transaction data points, When a forecast is requested, Then the system must automatically use the LightGBM fallback model (not TFT)
- Then the forecast display must include a badge: "Using Sparse-Data Model — Limited historical data available"
- Then category-level priors must be applied to anchor the sparse SKU forecast

**Priority:** P0 | **Estimate:** 8 pts

---

## EP-03: Inventory Optimization

### IO-001
**As a** Procurement Manager,  
**I want to** see the recommended safety stock level for each SKU,  
**So that** I can maintain my target service level without over-investing in inventory.

**Acceptance Criteria:**
- Given a user sets a service-level target (e.g., 97.5%) in settings, Then the system must calculate and display recommended safety stock quantities per SKU
- Then each recommendation must show: current safety stock, recommended safety stock, delta (units and $), and the service-level probability achieved at each level
- Then recommendations must update automatically when a new forecast is generated or lead time data changes in ERP

**Priority:** P0 | **Estimate:** 8 pts

---

### IO-006
**As a** CFO,  
**I want to** see the total working capital impact of implementing DemandSenseAI's recommendations,  
**So that** I can quantify the ROI and justify the investment to the board.

**Acceptance Criteria:**
- Given safety stock recommendations have been generated, Then the ROI dashboard must display: estimated inventory reduction ($), estimated carrying cost savings ($, annualized), estimated stockout revenue recovery ($), net working capital improvement
- Then figures must be calculated using customer's own COGS, carrying cost %, and stockout cost data (entered during onboarding)
- Then the dashboard must be exportable as a PDF with the customer's logo for board presentations

**Priority:** P1 | **Estimate:** 8 pts

---

## EP-04: Alerts & Anomalies

### AA-001
**As a** Demand Planner,  
**I want to** receive an alert when actual demand significantly deviates from forecast,  
**So that** I can investigate and adjust replenishment plans before a stockout or overstock occurs.

**Acceptance Criteria:**
- Given actual sales data is ingested daily, When a SKU's 7-day rolling demand deviates >2 standard deviations from its forecast, Then the system must generate an alert within 1 hour of detecting the deviation
- Then the alert must include: SKU ID/name, magnitude of deviation (% and units), AI classification of anomaly type (spike/collapse/data error), plain-English explanation of likely cause
- Then alerts must be routable to email, Slack, and in-app notification channels

**Priority:** P1 | **Estimate:** 8 pts

---

## EP-05: Scenario Simulation

### SS-007 *(High-Value Story)*
**As a** Demand Planning Manager,  
**I want to** model the inventory impact of a planned promotional price reduction before committing to the marketing calendar,  
**So that** I can negotiate pre-positioned safety stock with my 3PL partner 6 weeks in advance.

**Acceptance Criteria:**
- Given a user selects ≥1 SKU and inputs a promotional discount % (1–80%) and date range, When the user runs the simulation, Then the system must return a projected demand uplift curve with 80% and 95% confidence intervals within 12 seconds
- Then the display must show: projected demand uplift curve, recommended safety stock adjustment (units), estimated incremental inventory cost ($), and recommended pre-build start date
- Then the user must be able to export the simulation as a PDF report for sharing with 3PL partners
- Given the simulation is complete, Then the user must be able to save it to a "Simulations Library" for future reference

**Priority:** P1 | **Estimate:** 13 pts

---

### SS-003
**As a** Supply Chain Director,  
**I want to** model the impact of a supplier lead time increase on my inventory position,  
**So that** I can proactively adjust reorder points before a disruption affects service levels.

**Acceptance Criteria:**
- Given a user selects a supplier and inputs a lead time increase (days), When the simulation runs, Then the system must display: revised reorder point per affected SKU, projected service level impact, additional safety stock required (units and $), recommended order acceleration timeline
- Then the simulation must process portfolios of up to 5,000 SKUs in ≤30 seconds

**Priority:** P1 | **Estimate:** 8 pts

---

## EP-06: ERP Integration

### ERP-001
**As an** ERP Administrator,  
**I want** DemandSenseAI to write reorder recommendations directly to our ERP as draft purchase orders,  
**So that** our procurement team works from a single system without re-entering data.

**Acceptance Criteria:**
- Given a reorder point is crossed for a SKU, When the procurement manager approves the recommendation in DemandSenseAI, Then a draft purchase order must be created in the connected ERP within 60 seconds
- Then the draft PO must include: SKU, quantity, preferred supplier (from ERP master data), suggested delivery date based on lead time
- Then the draft PO must be flagged as "AI-Generated" for audit visibility
- Given ERP write fails, Then the system must retry 3 times and alert the ERP Administrator if all retries fail

**Priority:** P1 | **Estimate:** 13 pts

---

## EP-07: Admin & Settings

### AS-001
**As a** System Admin,  
**I want to** configure user roles and permissions,  
**So that** demand planners can run forecasts but only directors can approve ERP write-backs.

**Acceptance Criteria:**
- Given an admin accesses user management, Then the system must support 4 roles: Admin, Supply Chain Director, Demand Planner, Read-Only
- Then ERP write-back approval must require Supply Chain Director or Admin role
- Then role changes must take effect within 60 seconds and be logged in the audit trail

**Priority:** P0 | **Estimate:** 5 pts
