# 03 Competitive intelligence framework

## Landscape segments
1. Foundation model and cloud AI platforms
2. Horizontal enterprise AI applications (copilots, agents, assistants)
3. Vertical AI specialists (legal, healthcare, finance, insurance, manufacturing)
4. AI embedded in incumbent SaaS (CRM, ERP, ITSM, HR, collaboration)
5. Data and MLOps infrastructure (data platforms, vector stores, observability, governance)
6. Services and integrators
7. Open-source and build-in-house alternatives

## Funnel for competitor selection
Long list (30-40) -> filter by buyer overlap, frequency in deals, momentum -> priority set (8-12).

Track in `templates/competitor_long_list.csv`.

## Profile dimensions
Company, offering, target customers, positioning, pricing, go-to-market, trust and compliance, strengths and weaknesses, momentum signals, strategic threat (1-5). Template: `templates/competitor_profile.csv`.

## Matrices
- Feature parity: `templates/feature_matrix.csv` (0 none, 1 basic, 2 strong, 3 best in class)
- Pricing and packaging: `templates/pricing_matrix.csv`
- Messaging map: claims, buzzwords, proof points per competitor
- Perceptual map: two survey-derived axes (e.g., ease of deployment vs. customization depth); see `src/perceptual_map.py`
- Channel map: where each competitor sells and who influences the deal

## Win/loss program
10-15 interviews (half won, half lost) using `instruments/win_loss_interview_guide.md`.

## Scoring
`src/competitor_scoring.py` computes weighted feature scores and a threat index from the feature matrix and buyer-derived weights.

Threat index = 0.4 x weighted feature score (normalized) + 0.3 x momentum + 0.3 x buyer overlap.

## Evidence rules
Tag each claim with a source and date. Weight customer and independent evidence above vendor claims. Mark single-source claims.
