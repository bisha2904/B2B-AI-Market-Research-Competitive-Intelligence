"""Weighted feature score and threat index from templates/feature_matrix.csv and competitor_signals.csv."""
import pandas as pd


def score(features: pd.DataFrame, signals: pd.DataFrame) -> pd.DataFrame:
    w = features["weight"] / features["weight"].sum()
    comps = [c for c in features.columns if c not in ("capability", "weight")]
    fs = pd.Series({c: float((features[c] * w).sum()) for c in comps}, name="weighted_feature_score")
    out = fs.to_frame()
    out["feature_norm"] = out["weighted_feature_score"] / 3.0  # max score is 3
    sig = signals.set_index("company")
    out = out.join(sig, how="left")
    out["threat_index"] = (0.4 * out["feature_norm"] + 0.3 * out["momentum_1to5"] / 5 + 0.3 * out["buyer_overlap_1to5"] / 5).round(3)
    return out.sort_values("threat_index", ascending=False).round(3)
