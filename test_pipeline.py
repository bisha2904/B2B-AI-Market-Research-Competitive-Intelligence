import pandas as pd
from src import generate_synthetic_survey as g, clean_data, segmentation, driver_analysis, funnel, market_sizing, competitor_scoring
from src.config import ROOT


def test_generate_and_clean():
    df = g.generate(200)
    assert len(df) == 200
    clean, flags = clean_data.clean(df)
    assert 0 < len(clean) < 200
    assert flags["any_flag"].sum() == 200 - len(clean)


def test_analysis_modules():
    df, _ = clean_data.clean(g.generate(300))
    seg, profile, _ = segmentation.segment(df)
    assert "segment" in seg and abs(profile["share"].sum() - 1) < 0.01
    assert len(driver_analysis.importance_ranking(df)) == 12
    assert not driver_analysis.key_drivers(df).empty
    assert (funnel.funnel(df)["awareness"] >= funnel.funnel(df)["usage"]).all()


def test_sizing_and_scoring():
    s = market_sizing.size(pd.read_csv(ROOT / "templates" / "market_sizing_inputs.csv"))
    assert s.iloc[-1]["segment"] == "TOTAL"
    assert s["tam_usd_low"].iloc[-1] <= s["tam_usd_high"].iloc[-1]
    c = competitor_scoring.score(pd.read_csv(ROOT / "templates" / "feature_matrix.csv"),
                                 pd.read_csv(ROOT / "templates" / "competitor_signals.csv"))
    assert c["threat_index"].between(0, 1).all()
