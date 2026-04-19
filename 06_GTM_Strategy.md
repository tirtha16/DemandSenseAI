# Go-to-Market (GTM) Strategy — DemandSenseAI

## Document Control

| Field | Detail |
|-------|--------|
| **Version** | 1.0 |
| **Status** | Draft — Pending CFO Pricing Approval |
| **Date** | April 2026 |
| **Owner** | AI Product Manager + Product Marketing Manager |

---

## 1. Market Opportunity

### Total Addressable Market (TAM)
- Global supply chain AI market: $12.8B (2026), growing at 23% CAGR
- Demand planning and forecasting software segment: $2.1B
- Mid-market focus (companies $50M–$500M revenue): ~$650M serviceable addressable market (SAM)

### Market Gap
Legacy APS vendors (o9 Solutions, Blue Yonder, Kinaxis) require $300K+ ACV and 12-month implementations — priced out of mid-market reach. Excel-based forecasting (60% of mid-market today) cannot incorporate external signals or optimize inventory dynamically. No current solution combines: forecast accuracy + explainability + ≤5-day time-to-value at mid-market pricing.

---

## 2. Ideal Customer Profile (ICP)

### Primary ICP
| Attribute | Criteria |
|-----------|----------|
| **Company size** | $50M–$500M annual revenue |
| **Industry** | Retail (grocery, fashion, home goods), CPG manufacturing |
| **ERP system** | SAP S/4HANA, Oracle NetSuite, or Manhattan Associates |
| **SKU portfolio** | 5,000–200,000 active SKUs |
| **Current state** | Excel/basic APS (not SAP IBP, o9, or Blue Yonder) |
| **Pain signal** | ≥2 stockout incidents per quarter OR >20% excess inventory as % of revenue |
| **Buyer signal** | Active supply chain transformation initiative OR recent ERP upgrade |

### Secondary ICP
| Attribute | Criteria |
|-----------|----------|
| **Company size** | $500M–$2B annual revenue |
| **Current state** | Legacy APS (Manugistics, legacy JDA) seeking modern replacement |
| **Pain signal** | Black box forecasts causing loss of planner trust |

### Negative ICP (Do Not Target)
- Companies currently live on SAP IBP, o9, or Blue Yonder (switching cost too high)
- Companies with <12 months of transaction history (model performance cannot be guaranteed)
- Pure marketplace sellers without physical inventory

---

## 3. Competitive Positioning

### Competitive Landscape

| Competitor | Strength | Weakness | Our Counter |
|------------|----------|----------|-------------|
| SAP IBP | Deep SAP integration | $300K+ ACV, 12-month implementation, no external signals | Mid-market price + 5-day onboarding + external signals |
| o9 Solutions | Strong scenario planning | Complex, expensive, enterprise-only | Simplicity + speed |
| Blue Yonder | Logistics integration | Legacy tech stack, poor UX | Modern UI + explainability |
| Kinaxis | Strong concurrent planning | $400K+ ACV, manufacturing-focused | Retail/CPG focus + price |
| Excel (status quo) | Free, familiar | No AI, no optimization, no alerts | Proven ROI in 90 days |

### Positioning Statement
> "DemandSenseAI is the only demand forecasting platform that explains every forecast in plain English, connects to any ERP in 5 days, and improves forecast accuracy by 30% — or your money back."

### Key Differentiators (ranked by ICP importance)
1. **Explainability** — "Why this forecast?" in plain English builds planner trust and stakeholder buy-in
2. **Time-to-value** — ≤5-day onboarding vs. 6–12 months for enterprise alternatives
3. **Price** — $15K–$120K ACV vs. $300K+ for enterprise APS
4. **External signals** — Weather, social trends, macroeconomic data built-in
5. **ERP neutrality** — Works across SAP, NetSuite, and Manhattan (not locked to one ecosystem)

---

## 4. Pricing Model

### Structure: Consumption-Based SaaS

| Tier | SKU-days/month | Monthly Price | Annual Price (est.) |
|------|---------------|---------------|----------------------|
| **Starter** | Up to 1M SKU-days | $800 | ~$9,600 |
| **Growth** | 1M–5M SKU-days | $3,200 | ~$38,400 |
| **Scale** | 5M–20M SKU-days | $10,000 | ~$120,000 |
| **Enterprise** | >20M SKU-days | Custom | Custom |

*SKU-day = 1 SKU forecasted for 1 day (e.g., a portfolio of 10,000 SKUs with a 30-day forecast = 300,000 SKU-days)*

### Pricing Rationale
- $0.0008/SKU-day supports 68%+ gross margin at $0.00025/SKU-day COGS (per Technical Architecture cost model)
- Consumption-based pricing aligns cost with customer value — larger portfolios pay more, smaller customers not priced out
- Annual contracts offered at 15% discount vs. monthly to support ARR predictability

### Risk Reversal
- **30-day free trial** — full product access, up to 500,000 SKU-days, no credit card required
- **90-day accuracy guarantee** — if 30-day MAPE improvement vs. baseline is <20% within 90 days, customer receives full refund of first 3 months of subscription
- *Note: guarantee applies only to customers meeting minimum data requirements (DQS ≥85, ≥12 months history)*

---

## 5. Sales Motion

### Land-and-Expand
1. **Land:** Sign a single business unit or category (e.g., grocery frozen foods) on Starter/Growth tier via free trial conversion
2. **Prove ROI:** Demonstrate MAPE improvement and inventory savings within 90 days (ROI dashboard in-product)
3. **Expand:** Expand to full SKU portfolio, additional business units, or international supply chains — driving natural ACV growth without sales effort

### Sales Channels

| Channel | Description | Target Contribution (Year 1) |
|---------|-------------|------------------------------|
| Direct inside sales | Outbound to ICP list; demo → free trial → conversion | 60% of new ACV |
| SAP marketplace | Inbound from SAP App Center listing; self-serve trial | 25% of new ACV |
| Partner referrals | Supply chain consultants (Accenture, Deloitte SC practices) | 15% of new ACV |

### Sales Cycle Estimate
- SMB / Starter tier: 2–4 weeks (self-serve trial → credit card)
- Mid-market / Growth tier: 6–10 weeks (demo → pilot → procurement)
- Scale tier: 8–14 weeks (RFP → security review → contract)

---

## 6. Launch Plan

### Pre-Launch (Month 10–11)
- [ ] SAP marketplace listing submitted and approved
- [ ] Sales deck, battle cards, and competitive cheat sheet published
- [ ] ROI calculator (Excel + in-product) finalized with CFO sign-off
- [ ] 2 pilot customer case studies published (with customer approval)
- [ ] Free trial environment configured and penetration-tested
- [ ] SDR outbound sequence targeting 500 ICP accounts built in Outreach

### GA Launch (Month 12, Week 1)
- [ ] Press release distributed to supply chain trade press (Supply Chain Dive, Gartner analyst briefing)
- [ ] Launch webinar: "How [Pilot Customer A] reduced stockouts 22% in 90 days"
- [ ] SAP App Center listing goes live with 30-day free trial CTA
- [ ] LinkedIn campaign targeting Supply Chain Directors at ICP companies
- [ ] Product Hunt launch (B2B SaaS audience)

### Post-Launch (Month 12, Weeks 2–4)
- [ ] First 10 customer target: track daily in CRM
- [ ] Weekly GTM retrospective: conversion funnel analysis, messaging refinement
- [ ] Customer success check-in calls at Day 7, Day 30 of each new customer

---

## 7. Customer Success & Retention

| Metric | Target | Action if Below Target |
|--------|--------|------------------------|
| Time-to-first-forecast | ≤5 business days | Solutions Eng escalation to PM |
| 30-day MAPE improvement | ≥20% | ML Engineer engagement + model tuning sprint |
| 90-day NPS | ≥40 | QBR with customer champion + roadmap preview |
| 12-month GRR | ≥92% | Churn risk scoring model; proactive CSM outreach |
