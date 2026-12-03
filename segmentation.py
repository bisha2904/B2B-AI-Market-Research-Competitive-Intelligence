"""K-means segmentation on importance, barriers, maturity and buying behavior."""
import numpy as np
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
from sklearn.preprocessing import StandardScaler
from .config import SEED


def segment(df: pd.DataFrame, k_range=range(2, 7)):
    cols = [c for c in df.columns if c.startswith(("imp_", "barrier_"))] + ["ai_stage", "budget_trend", "cycle_months", "stakeholders"]
    X = StandardScaler().fit_transform(df[cols])
    scores = {k: silhouette_score(X, KMeans(k, n_init=10, random_state=SEED).fit_predict(X)) for k in k_range}
    best = max(scores, key=scores.get)
    labels = KMeans(best, n_init=10, random_state=SEED).fit_predict(X)
    out = df.assign(segment=labels)
    profile = out.groupby("segment")[cols].mean().round(2)
    profile.insert(0, "share", out["segment"].value_counts(normalize=True).sort_index().round(3))
    return out, profile, pd.Series(scores, name="silhouette")
