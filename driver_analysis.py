"""Key driver analysis: which importance/barrier/perception items relate to intent_expand."""
import numpy as np
import pandas as pd
from sklearn.linear_model import Ridge
from sklearn.preprocessing import StandardScaler


def importance_ranking(df: pd.DataFrame) -> pd.DataFrame:
    cols = [c for c in df.columns if c.startswith("imp_")]
    m = df[cols].mean().sort_values(ascending=False)
    top2 = (df[cols] >= 4).mean()
    return pd.DataFrame({"mean_importance": m.round(2), "top2_box": top2[m.index].round(3)}).rename_axis("attribute")


def key_drivers(df: pd.DataFrame, target: str = "intent_expand") -> pd.DataFrame:
    feats = [c for c in df.columns if c.startswith(("barrier_", "imp_"))] + ["roi_realized", "ai_stage", "budget_trend"]
    X = StandardScaler().fit_transform(df[feats])
    y = df[target].astype(float)
    model = Ridge(alpha=5.0).fit(X, y)
    res = pd.DataFrame({"feature": feats, "std_coefficient": model.coef_.round(3)})
    res["abs"] = res["std_coefficient"].abs()
    return res.sort_values("abs", ascending=False).drop(columns="abs").reset_index(drop=True)
