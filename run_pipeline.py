"""Run the full analysis. Usage: python -m src.run_pipeline --input data/synthetic/survey_synthetic.csv"""
import argparse
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from .config import OUT, ROOT
from . import clean_data, segmentation, driver_analysis, funnel, perceptual_map, market_sizing, competitor_scoring


def main(argv=None):
    p = argparse.ArgumentParser()
    p.add_argument("--input", required=True)
    a = p.parse_args(argv)
    OUT.mkdir(exist_ok=True)
    raw = pd.read_csv(a.input)
    df, flags = clean_data.clean(raw)
    flags.to_csv(OUT / "quality_flags.csv", index=False)
    print(f"Respondents: {len(raw)} raw -> {len(df)} clean ({len(raw) - len(df)} removed)")

    seg_df, profile, sil = segmentation.segment(df)
    profile.to_csv(OUT / "segment_profiles.csv"); sil.to_csv(OUT / "segmentation_silhouette.csv")
    seg_df[["respondent_id", "segment"]].to_csv(OUT / "segment_assignments.csv", index=False)

    imp = driver_analysis.importance_ranking(df); imp.to_csv(OUT / "importance_ranking.csv")
    driver_analysis.key_drivers(df).to_csv(OUT / "key_drivers.csv", index=False)

    f = funnel.funnel(df); f.to_csv(OUT / "vendor_funnel.csv", index=False)
    ax = f.set_index("vendor")[["awareness", "consideration", "usage"]].plot(kind="bar", figsize=(8, 4.5))
    ax.set_ylabel("Share of respondents"); ax.set_title("Vendor funnel"); plt.tight_layout()
    plt.savefig(OUT / "vendor_funnel.png", dpi=150); plt.close()

    ratings = perceptual_map.vendor_ratings(df); ratings.to_csv(OUT / "vendor_ratings.csv")
    perceptual_map.plot_map(ratings, OUT / "perceptual_map.png").to_csv(OUT / "perceptual_map_loadings.csv")

    sizing_in = pd.read_csv(ROOT / "templates" / "market_sizing_inputs.csv")
    market_sizing.size(sizing_in).to_csv(OUT / "market_sizing.csv", index=False)

    comp = competitor_scoring.score(pd.read_csv(ROOT / "templates" / "feature_matrix.csv"),
                                    pd.read_csv(ROOT / "templates" / "competitor_signals.csv"))
    comp.to_csv(OUT / "competitor_scores.csv")
    print("Outputs written to", OUT)


if __name__ == "__main__":
    main()
