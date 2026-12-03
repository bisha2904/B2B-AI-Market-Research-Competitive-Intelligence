# 02 Research design

## Phases
| Phase | Weeks | Activities |
|---|---|---|
| 0 Kickoff | 1 | Confirm scope, stakeholders, success criteria |
| 1 Secondary research | 1-3 | Analyst coverage, filings, earnings calls, job postings, funding data, reviews, regulation |
| 2 Competitive intelligence | 2-5 | Profiles, product teardown, pricing capture, messaging, win/loss |
| 3 Qualitative | 4-7 | 20-30 in-depth interviews |
| 4 Quantitative | 6-9 | Survey n=300-600 with MaxDiff and pricing modules |
| 5 Synthesis | 9-11 | Triangulation, segmentation, sizing, strategy options |
| 6 Reporting | 11-12 | Report, executive readout, data appendix |

## Respondent groups
- Economic buyers: CIO, CTO, CDO, CFO, business unit heads
- Technical evaluators: data/ML leads, architects, engineering leads
- Risk and governance: CISO, legal, compliance, procurement, privacy
- End users: managers and practitioners using AI daily
- Channel: integrators, resellers, consultants
- Non-adopters and lapsed pilots

## Sampling plan (survey, n=400 default)
| Dimension | Quota |
|---|---|
| Company size | 30% mid-market (100-999), 40% large (1,000-9,999), 30% enterprise (10,000+) |
| Industry | Financial services, healthcare, retail/e-commerce, manufacturing, technology, telecom, public sector |
| Role | >=40% economic buyers, 30% technical evaluators, remainder influencers |
| AI maturity | Exploring, piloting, production |

n=400 gives about +/-5% margin of error at total level; subgroup cuts are directional.

## Data sources
- Secondary: analyst reports, industry bodies, regulators, filings, earnings transcripts, patent/funding databases, review sites (G2, Gartner Peer Insights), job-posting trends, package/GitHub activity
- Primary: interviews, B2B panel survey, expert network calls, win/loss interviews
- Signals: web traffic estimates, search trends, content themes, LinkedIn/Reddit listening

## Quality controls
- Screener removes vendors, competitors and students
- Attention check and speeder flag (< 40% of median duration)
- Straight-lining and duplicate detection (see `src/clean_data.py`)
- Pilot test with 10-15 respondents before full launch
