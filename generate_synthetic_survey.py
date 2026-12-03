"""Generate a SYNTHETIC survey dataset to test the pipeline. Not real market data."""
import numpy as np
import pandas as pd
from .config import *


def generate(n: int = 400, seed: int = SEED) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    df = pd.DataFrame({"respondent_id": [f"R{i:04d}" for i in range(n)]})
    df["role"] = rng.choice(["CIO/CTO/CDO", "BU head", "Data/ML lead", "Eng/IT lead", "Security/Legal", "Procurement"],
                            n, p=[.2, .2, .15, .15, .15, .15])
    df["decision_role"] = rng.choice(["Final", "Influence", "Evaluate"], n, p=[.4, .35, .25])
    df["company_size"] = rng.choice(SIZES, n, p=[.3, .4, .3])
    df["industry"] = rng.choice(INDUSTRIES, n)
    df["ai_stage"] = rng.choice([1, 2, 3, 4], n, p=[.15, .3, .35, .2])
    df["budget_trend"] = np.clip(rng.normal(3.8, 0.9, n).round(), 1, 5).astype(int)
    df["build_vs_buy"] = rng.integers(1, 6, n)
    df["cycle_months"] = np.clip(rng.gamma(4, 1.3, n).round(), 1, 18).astype(int)
    df["stakeholders"] = np.clip(rng.poisson(6, n), 2, 15)
    df["stall_reason"] = rng.choice(["Security review", "Legal/contract", "Data readiness", "Integration",
                                     "Budget", "Unclear ROI", "Internal alignment"], n,
                                    p=[.2, .12, .2, .15, .08, .15, .1])
    df["pricing_pref"] = rng.choice(["Per seat", "Usage", "Outcome", "Platform fee"], n, p=[.35, .2, .15, .3])
    latent = rng.normal(0, 1, n)  # latent satisfaction drives outcomes
    for a in IMPORTANCE:
        base = {"security": 4.3, "integration": 4.1, "accuracy": 4.2, "price": 3.7}.get(a, 3.5)
        df[f"imp_{a}"] = np.clip((base + rng.normal(0, .9, n)).round(), 1, 5).astype(int)
    for b in BARRIERS:
        base = {"data_readiness": 3.9, "integration": 3.7, "governance": 3.6, "cost": 3.3}.get(b, 3.2)
        df[f"barrier_{b}"] = np.clip((base + rng.normal(0, 1, n)).round(), 1, 5).astype(int)
    strength = rng.normal(3.5, .4, len(VENDORS))
    popularity = np.linspace(.9, .35, len(VENDORS))
    for v, s, pop in zip(VENDORS, strength, popularity):
        aware = rng.random(n) < pop
        consider = aware & (rng.random(n) < .6)
        use = consider & (rng.random(n) < .45)
        df[f"aware_{v}"] = aware.astype(int)
        df[f"consider_{v}"] = consider.astype(int)
        df[f"use_{v}"] = use.astype(int)
        nps = np.clip((s * 2 + latent * 1.5 + rng.normal(0, 1.5, n)).round(), 0, 10)
        df[f"nps_{v}"] = np.where(use, nps, np.nan)
        for a in VENDOR_ATTRS:
            off = rng.normal(0, .5)
            r = np.clip((s + off + .3 * latent + rng.normal(0, .8, n)).round(), 1, 5)
            df[f"rate_{v}_{a}"] = np.where(aware, r, np.nan)
    df["roi_expected"] = np.clip((3.6 + rng.normal(0, .8, n)).round(), 1, 5).astype(int)
    df["roi_realized"] = np.clip((3.0 + .5 * latent + rng.normal(0, .9, n)).round(), 1, 5).astype(int)
    df["intent_expand"] = np.clip((3.4 + .6 * latent + .2 * (df["ai_stage"] - 2) + rng.normal(0, .8, n)).round(), 1, 5).astype(int)
    df["intent_switch"] = np.clip((2.6 - .5 * latent + rng.normal(0, .9, n)).round(), 1, 5).astype(int)
    df["duration_sec"] = np.clip(rng.normal(1000, 280, n), 120, None).round().astype(int)
    df["attention_check"] = (rng.random(n) > .03).astype(int)
    # inject a few bad rows to exercise cleaning
    bad = rng.choice(n, 8, replace=False)
    df.loc[bad[:4], "duration_sec"] = 120
    df.loc[bad[4:], [f"imp_{a}" for a in IMPORTANCE]] = 3
    return df.copy()


if __name__ == "__main__":
    SYN.mkdir(parents=True, exist_ok=True)
    out = SYN / "survey_synthetic.csv"
    generate().to_csv(out, index=False)
    print(f"Wrote {out}")
