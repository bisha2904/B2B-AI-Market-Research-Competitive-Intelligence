"""Perceptual map: PCA of vendor mean ratings, saved as PNG."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from sklearn.decomposition import PCA
from .config import VENDORS, VENDOR_ATTRS


def vendor_ratings(df: pd.DataFrame) -> pd.DataFrame:
    rows = {v: {a: df[f"rate_{v}_{a}"].mean() for a in VENDOR_ATTRS} for v in VENDORS if f"rate_{v}_{VENDOR_ATTRS[0]}" in df}
    return pd.DataFrame(rows).T.round(2)


def plot_map(ratings: pd.DataFrame, path):
    pca = PCA(n_components=2)
    xy = pca.fit_transform(ratings - ratings.mean())
    fig, ax = plt.subplots(figsize=(7, 6))
    ax.scatter(xy[:, 0], xy[:, 1])
    for name, (x, y) in zip(ratings.index, xy):
        ax.annotate(name, (x, y), textcoords="offset points", xytext=(5, 5))
    ax.axhline(0, lw=.5); ax.axvline(0, lw=.5)
    ax.set_xlabel(f"Component 1 ({pca.explained_variance_ratio_[0]:.0%} var)")
    ax.set_ylabel(f"Component 2 ({pca.explained_variance_ratio_[1]:.0%} var)")
    ax.set_title("Perceptual map (synthetic data)" if "synthetic" in str(path) else "Perceptual map")
    fig.tight_layout(); fig.savefig(path, dpi=150); plt.close(fig)
    return pd.DataFrame(pca.components_.T, index=ratings.columns, columns=["pc1_loading", "pc2_loading"]).round(3)
