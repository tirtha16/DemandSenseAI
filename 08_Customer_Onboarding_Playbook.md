# Customer Onboarding Playbook — DemandSenseAI

## Document Control

| Field | Detail |
|-------|--------|
| **Version** | 1.0 |
| **Owner** | Solutions Engineer Lead |
| **SLA** | First live forecast delivered in ≤5 business days |
| **Date** | April 2026 |

---

## 1. Purpose

This playbook codifies the repeatable process for delivering a new customer's first live forecast in ≤5 business days. Every Solutions Engineer follows this playbook for every new customer, regardless of ERP type or industry vertical.

The 5-day onboarding SLA is a core product promise (and a GTM differentiator). Deviating from this playbook without PM approval violates the customer's contractual expectation.

---

## 2. Pre-Onboarding Checklist (Complete Before Day 1)

Completed by: Solutions Engineer during contract finalization (1 week before onboarding start)

- [ ] Contract signed and billing configured in CRM
- [ ] Customer's ERP system confirmed (SAP S/4HANA / NetSuite / Manhattan / CSV)
- [ ] Customer Data Contact identified (name, email, phone — typically IT or Data Manager)
- [ ] Customer Champion identified (Demand Planning Manager or Supply Chain Director)
- [ ] Data sufficiency pre-screened: customer has ≥12 months of transaction history
- [ ] Onboarding kickoff call scheduled: Day 1, 10am customer timezone
- [ ] DemandSenseAI tenant provisioned in production environment (request via internal #onboarding Slack channel, 24-hour SLA from DevOps)
- [ ] Welcome email sent to customer (Template ONB-001)

---

## 3. Day-by-Day Playbook

---

### Day 1 — Data Extraction & Quality Assessment

**Goal:** Customer data loaded into Bronze layer; Data Quality Score generated.  
**DRI:** Solutions Engineer  
**Customer Contact Required:** Data Contact (IT/Data Manager)

#### Morning (Kickoff Call — 60 minutes)
1. Introduce DemandSenseAI onboarding process and Day 1–5 plan
2. Review data extraction requirements:
   - Transaction history: 2+ years of daily sales/shipment records
   - Required fields: date, SKU ID, SKU description, category, quantity, unit price, location/DC
   - Optional but valuable: customer ID (for demand disaggregation), promo flag
3. Provide the Data Extraction Template (Template ONB-002) matching customer's ERP system
4. Walk customer Data Contact through ERP export steps (reference ERP-specific sub-guides in Appendix A)
5. Set Day 1 goal: data extract delivered to DemandSenseAI SFTP or API by 3pm customer timezone

#### Afternoon (Data Ingestion & DQS)
1. Receive customer data extract via SFTP upload, CSV upload, or ERP API connection
2. Trigger Bronze layer ingestion pipeline — estimated runtime: 15–45 minutes depending on data volume
3. Review Data Quality Score report:

| DQS Score | Action |
|-----------|--------|
| 85–100 | Proceed automatically to Day 2 |
| 70–84 | Review specific issues with customer Data Contact (same day call) |
| <70 | Escalate to PM immediately; initiate Data Preparation Sprint (see Section 5) |

4. If DQS 70–84: share DQS report with customer, walk through each flagged issue, agree on remediation steps, schedule re-upload for Day 2 AM
5. Log DQS score and issues in the customer's onboarding tracker (Notion/Confluence)

#### Day 1 Deliverables
- [ ] Data received from customer
- [ ] DQS report generated and reviewed
- [ ] If DQS <85: remediation plan agreed with customer

---

### Day 2 — Feature Engineering & Model Training

**Goal:** Feature engineering pipeline complete; model training initiated.  
**DRI:** Solutions Engineer (coordination) + ML Engineer (on-call for Day 2–3)  
**Customer Contact Required:** None (background processing day)

#### Morning
1. Confirm DQS ≥85 (re-run if customer submitted remediated data)
2. Trigger Silver layer dbt transformation pipeline — estimated runtime: 30–90 minutes
3. Trigger Gold layer feature engineering pipeline — estimated runtime: 1–3 hours depending on SKU count
4. Initiate model training job on AWS SageMaker:
   - Training on customer's data begins automatically upon Gold layer completion
   - Estimated training time: 2–6 hours (SAP TFT primary model)
   - If portfolio has >30% SKUs with <500 data points: LightGBM fallback pre-training triggered in parallel

#### Afternoon
1. Monitor training job completion in SageMaker console
2. Run automated model evaluation: new model vs. naïve seasonal baseline on last 30 days of customer data
3. **Quality Gate:** New model must beat naïve seasonal baseline by ≥10%
   - If pass: proceed to Day 3
   - If fail: activate LightGBM fallback (see Decision Tree in Section 4); do NOT involve customer yet

4. Prepare customer-facing summary of data profile (top 20 SKUs by volume, category distribution, seasonal patterns detected)

#### Day 2 Deliverables
- [ ] Feature engineering pipeline complete
- [ ] Model training complete
- [ ] Automated quality gate passed (≥10% improvement over baseline)

---

### Day 3 — Dashboard Provisioning & Internal Validation

**Goal:** Customer dashboard live; top-20 SKU forecasts internally validated before customer preview.  
**DRI:** Solutions Engineer  
**Customer Contact Required:** None

#### Morning
1. Provision customer-facing DemandSenseAI dashboard:
   - Configure customer branding (logo, color scheme)
   - Set default service-level target (97.5% — can be adjusted by customer)
   - Configure ERP write-back permissions (requires customer Data Contact approval — email Template ONB-003)
2. Run full portfolio forecast: generate 7/30/90-day forecasts for all customer SKUs
3. Review top-20 SKUs by volume for obvious anomalies:
   - Forecasts that show implausible spikes or drops
   - Explanations that reference signals inconsistent with the SKU's category
   - Confidence levels flagged as "Low" on >30% of top-20 SKUs

#### Afternoon
1. Validate explainability output for top-20 SKUs — do explanations reference recognizable patterns?
2. Prepare Day 4 demo script: select 5 representative SKUs covering different patterns (seasonal, flat, promotional, declining, new)
3. Configure alert thresholds for anomaly detection (default: 2 standard deviations; adjustable by customer)
4. Set up customer user accounts and send access invitations (Template ONB-004)

#### Day 3 Deliverables
- [ ] Dashboard provisioned and internally validated
- [ ] Top-20 SKU forecasts reviewed — no obvious anomalies
- [ ] Day 4 demo script prepared
- [ ] Customer user invitations sent

---

### Day 4 — Customer Demo & Validation

**Goal:** Customer reviews and validates forecasts; confidence established before full portfolio handoff.  
**DRI:** Solutions Engineer  
**Customer Contact Required:** Demand Planning Manager (Champion) — required; Supply Chain Director — optional

#### Demo Call (90 minutes)

**Agenda:**
1. (10 min) Dashboard orientation — navigation, views, terminology
2. (20 min) Top-20 SKU forecast walkthrough
   - Show demand curve + confidence intervals
   - Walk through "Why this forecast?" explanation for 2–3 SKUs
   - Ask customer: "Does this explanation match your intuition about this product?"
3. (15 min) Safety stock recommendations
   - Show current vs. recommended safety stock for top-5 at-risk SKUs
   - Show estimated carrying cost impact of recommendations
4. (15 min) Alert configuration walkthrough
5. (15 min) Scenario simulation demo (one promotional simulation on a key SKU)
6. (15 min) Q&A + feedback collection

**Validation Questions to Ask the Customer:**
- "For this SKU — does the forecast direction feel right for the next 30 days?"
- "Are there any promotions or events we're missing that should be in the promotional calendar?"
- "Are there any SKUs in your portfolio you'd like us to look at specifically?"

#### Afternoon
1. Log all customer feedback in onboarding tracker
2. Address any immediate configuration requests (category filter adjustments, SKU exclusions for discontinued items)
3. If customer raises concerns about specific SKUs: investigate and respond within 4 hours

#### Day 4 Deliverables
- [ ] Demo call completed successfully
- [ ] Customer confirms forecasts are "directionally reasonable" for ≥80% of demonstrated SKUs
- [ ] Feedback logged and prioritized

---

### Day 5 — Full Portfolio Activation & Handoff

**Goal:** Customer is live, self-sufficient, and handed off to Customer Success.  
**DRI:** Solutions Engineer (handoff to Customer Success Manager)  
**Customer Contact Required:** Demand Planning Manager + Supply Chain Director

#### Morning
1. Activate full portfolio forecast for all SKUs (if not already active)
2. Configure final alert routing: email and/or Slack integration per customer preference
3. Verify ERP write-back connection (if approved): test draft PO creation with a non-critical SKU
4. Confirm all user accounts are active and users have logged in

#### Handoff Call (60 minutes)
**Attendees:** Solutions Engineer, Customer Success Manager, Demand Planning Manager, Supply Chain Director

**Agenda:**
1. (10 min) Confirm Day 1–5 outcomes and open items
2. (20 min) Customer Success Manager introduction and 30/60/90-day check-in cadence
3. (15 min) MAPE baseline measurement — record current forecast accuracy vs. customer's previous method (this is Day 0 baseline for the 90-day accuracy guarantee)
4. (10 min) Support channels: in-app chat, support@demandsenseai.com, emergency escalation path
5. (5 min) Upcoming feature roadmap preview

#### Day 5 Deliverables
- [ ] Full portfolio forecast active
- [ ] Alerts configured and tested
- [ ] MAPE baseline recorded in customer record
- [ ] Handoff to Customer Success Manager complete
- [ ] Onboarding complete — time logged (must be ≤5 business days from Day 1)

---

## 4. Decision Tree: Day 3 Model Quality Gate Failure

```
Day 3 Quality Gate: Does new model beat naïve seasonal baseline by ≥10%?
          │
    ┌─────┴─────┐
   YES          NO
    │            │
Proceed      Is >50% of portfolio LightGBM-eligible (sparse SKUs)?
             │
       ┌─────┴──────┐
      YES            NO
       │              │
  Retrain with     Re-run TFT with
  LightGBM         enhanced feature
  ensemble as      engineering
  primary model    (additional lag
  (2-hour job)     features, category
       │           priors)
       │              │
  Re-run          Re-run quality
  quality gate    gate (4-hour wait)
       │              │
  Pass?           Pass?
  │    │          │    │
 YES   NO        YES   NO
  │    │          │    │
Proceed Escalate  Proceed Escalate to
        to PM            PM + ML Lead
        (same day)       → delay Day 4
                         by 1 business day
                         + inform customer
```

---

## 5. Data Preparation Sprint (DQS < 70)

When DQS falls below 70, the standard 5-day playbook is paused. A Data Preparation Sprint is initiated:

1. **Notify customer** within 2 hours of DQS result — use Template ONB-005
2. **Schedule data audit workshop** with customer IT/Data team (2 hours, within 24 hours)
3. **Provide remediation guide** with step-by-step ERP data cleaning instructions for each flagged issue
4. **Target:** Customer resubmits clean data within 3 business days
5. **Restart 5-day clock** from Day 1 upon receipt of clean data (DQS ≥85)
6. **Communication:** PM notified of delay; customer informed of new go-live date

---

## 6. Escalation Contacts

| Issue | First Contact | Escalation |
|-------|--------------|------------|
| DQS <70 | Solutions Engineer | PM within 2 hours |
| Day 3 quality gate failure (double) | Solutions Engineer | ML Lead + PM |
| Customer dissatisfied with demo (Day 4) | Solutions Engineer | PM within 1 hour |
| ERP connection failure | Solutions Engineer | Backend Engineer on-call |
| Onboarding exceeds 5 business days | Solutions Engineer | PM — immediate |

---

## Appendix A: ERP-Specific Data Extraction Guides

- [SAP S/4HANA Export Guide](./appendices/sap_export_guide.md) *(to be created)*
- [Oracle NetSuite Export Guide](./appendices/netsuite_export_guide.md) *(to be created)*
- [Manhattan Associates Export Guide](./appendices/manhattan_export_guide.md) *(to be created)*
- [CSV Template & Field Definitions](./appendices/csv_template.md) *(to be created)*
