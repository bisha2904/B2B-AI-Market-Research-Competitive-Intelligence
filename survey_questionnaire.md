# Survey questionnaire (15-18 minutes)

Variable names in `code` match `templates/survey_codebook.csv` and the analysis pipeline.

## Section A: Screener
- S1 `role`: Which best describes your role? (CIO/CTO/CDO; CFO/Finance; Business unit head; Data/ML lead; Engineering/IT lead; Security/Risk/Legal; Procurement; Other -> terminate)
- S2 `decision_role`: Your involvement in AI purchases in the last 18 months? (Final decision; Strong influence; Evaluate/recommend; Use only -> terminate; None -> terminate)
- S3 `company_size`: Employees? (<100 terminate; 100-999; 1,000-9,999; 10,000+)
- S4 `industry`: Industry (list)
- S5 Do you or your company work for an AI vendor or market research firm? (Yes -> terminate)

## Section B: AI maturity and usage
- B1 `ai_stage`: Stage of AI adoption (Exploring; Piloting; In production in some areas; Scaled across functions)
- B2 `use_cases`: Which functions use AI today? (multi: customer support, software engineering, sales/marketing, finance ops, HR, IT ops, legal/compliance, supply chain, other)
- B3 `budget_trend`: AI budget change next 12 months (1 decrease large ... 5 increase large)
- B4 `annual_ai_spend_band`: Estimated annual AI spend band (<$50k; $50-250k; $250k-1M; $1-5M; >$5M)
- B5 `build_vs_buy`: Preferred approach (Buy; Mostly buy; Mixed; Mostly build; Build)

## Section C: Buying process
- C1 `cycle_months`: Months from trigger to contract in last AI purchase
- C2 `stakeholders`: Number of stakeholders involved
- C3 Who initiated? Who could block? (multi)
- C4 `stall_reason`: Biggest source of delay (Security review; Legal/contract; Data readiness; Integration; Budget; Unclear ROI; Internal alignment)

## Section D: Vendor selection importance (MaxDiff, 12-15 attributes; best/worst sets of 4-5)
Attributes (variables `imp_*`, rated 1-5 in the simplified form):
accuracy, security, integration, explainability, support, price, roadmap, references, data_residency, customization, time_to_value, ecosystem

## Section E: Vendor perception (for 10-12 named vendors, rotate order)
- E1 Awareness (aided)
- E2 Consideration
- E3 Currently use
- E4 Satisfaction (1-5), NPS (0-10) for current users
- E5 Rate each vendor 1-5 on: ease of deployment, customization depth, security trust, value for money, innovation

Variables: `aware_<vendor>`, `consider_<vendor>`, `use_<vendor>`, `nps_<vendor>`, `rate_<vendor>_<attribute>`.

## Section F: Barriers and risks
- F1 `barrier_*` (1-5): data readiness, skills, governance, hallucination risk, regulation, change management, integration, cost
- F2 Biggest single barrier (open end)

## Section G: Pricing
- G1 Van Westendorp: too cheap / bargain / getting expensive / too expensive (per user per month and per year)
- G2 Choice-based conjoint: pricing model (per seat / usage / outcome / platform fee) x price level x support tier x deployment
- G3 `pricing_pref`: Preferred pricing model

## Section H: ROI
- H1 `roi_realized` vs `roi_expected` (1-5)
- H2 `payback_months_expected`

## Section I: Future intent
- I1 `intent_expand` (1-5), I2 `intent_switch` (1-5), I3 `vendor_consolidation` (1-5)

## Section J: Quality control
- Attention check: "Select 'Somewhat agree' for this item."
- Open-end quality check
- Record `duration_sec`

## Termination and quotas
Apply quotas from `docs/02_research_design.md`. Screen-outs are logged but not stored with personal data.
