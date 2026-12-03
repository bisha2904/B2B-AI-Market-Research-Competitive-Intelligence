# B2B AI Market Research & Competitive Intelligence

A complete, reusable research project kit for studying how businesses buy, adopt and get value from AI products, and how vendors compete. It contains the plan, instruments, templates, analysis code and report skeletons needed to run the project end to end.

> **Status:** v1.0. All sample data in `data/synthetic/` is **synthetic** and exists only to test the pipeline. Replace it with real fieldwork before drawing conclusions.

## What is inside

| Folder | Purpose |
|---|---|
| `docs/` | Charter, research design, competitive framework, analysis plan, timeline and budget, risks, ethics |
| `instruments/` | Survey questionnaire, screener, interview guides, win/loss guide, consent form |
| `templates/` | CSV templates: competitor long list, profiles, feature and pricing matrices, trackers, codebook, risk register |
| `data/synthetic/` | Generated demo survey data (n=400) to test the analysis pipeline |
| `src/` | Python pipeline: data generation, cleaning, segmentation, driver analysis, funnel, market sizing, competitor scoring, perceptual map |
| `reports/templates/` | Executive summary, final report and battlecard skeletons |
| `tests/` | Smoke tests for the pipeline |
| `outputs/` | Generated tables and charts (git-ignored except `.gitkeep`) |

## Quick start

```bash
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
make demo        # generate synthetic data and run the full analysis pipeline
make test        # run smoke tests
```

Results appear in `outputs/`.

## Using it for a real project

1. Fill in `docs/01_project_charter.md` (scope, segment, geography, budget).
2. Build your competitor list in `templates/competitor_long_list.csv`, then profile the shortlist.
3. Program the survey from `instruments/survey_questionnaire.md`; keep variable names so `src/` works unchanged, or update `templates/survey_codebook.csv`.
4. Run interviews with the guides in `instruments/`; log them in `templates/interview_tracker.csv`.
5. Export real survey data to `data/raw/survey.csv` (git-ignored) and run `python -m src.run_pipeline --input data/raw/survey.csv`.
6. Write up with `reports/templates/`.

## Pipeline overview

```
generate_synthetic_survey.py -> data/synthetic/survey_synthetic.csv
                                      |
                                clean_data.py
                                      |
      +-------------+-----------------+----------------+----------------+
 segmentation.py  driver_analysis.py  funnel.py   perceptual_map.py  market_sizing.py
      |                  |               |               |                |
      +------------------+---------------+---------------+----------------+
                                      |
                                  outputs/
competitor_scoring.py  <- templates/feature_matrix.csv + weights
```

## Data and ethics

No personal data is stored in this repository. Never commit raw respondent data, transcripts or recordings. See `docs/07_ethics_and_compliance.md`.

## Contributing

See `CONTRIBUTING.md`. Issues and pull requests are welcome.

## License

MIT. See `LICENSE`.
