# 04 Analysis plan

| Method | Use | Code |
|---|---|---|
| Segmentation (k-means) | Group buyers by need, maturity, behavior | `src/segmentation.py` |
| Key driver analysis | Link attributes to satisfaction and intent | `src/driver_analysis.py` |
| Importance ranking (MaxDiff-style scores) | Rank vendor selection criteria | `src/driver_analysis.py` |
| Funnel analysis | Awareness -> consideration -> usage -> advocacy by vendor | `src/funnel.py` |
| Perceptual mapping (PCA) | Position vendors on perceived attributes | `src/perceptual_map.py` |
| Market sizing (top-down and bottom-up) | TAM / SAM / SOM ranges | `src/market_sizing.py` |
| Competitor scoring | Weighted feature and threat index | `src/competitor_scoring.py` |
| Jobs-to-be-done | Coded from interviews (manual) | `templates/insight_library.csv` |
| SWOT, Five Forces | Strategic synthesis (manual) | `reports/templates/final_report.md` |

## Triangulation rule
Each headline finding needs at least two independent sources (e.g., survey plus interviews). Flag single-source claims.

## Market sizing
- Top-down: published estimates, reconciled for definitions. Pull current figures and cite each source; analyst numbers differ widely.
- Bottom-up: target accounts x adoption rate x average annual contract value, by segment.
- Always present low / base / high scenarios with assumptions stated.

## Conjoint and Van Westendorp
Field these in a specialist survey tool (e.g., Sawtooth, Conjointly, Qualtrics). Import utilities to `data/raw/` and extend `src/`. The question design is in `instruments/survey_questionnaire.md`.

## Interview coding
Use inductive coding, then group into themes. Log each insight with source ID, quote (anonymized), theme, and confidence in `templates/insight_library.csv`.
