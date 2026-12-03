"""Bottom-up sizing: accounts x adoption x ACV, low/base/high. Replace PLACEHOLDER inputs with sourced numbers."""
import pandas as pd


def size(inputs: pd.DataFrame) -> pd.DataFrame:
    d = inputs.copy()
    for s in ["low", "base", "high"]:
        d[f"tam_usd_{s}"] = d["target_accounts"] * d[f"adoption_rate_{s}"] * d[f"acv_usd_{s}"]
    d["sam_usd_base"] = d["tam_usd_base"] * d["serviceable_share"]
    d["som_usd_base"] = d["sam_usd_base"] * d["obtainable_share_base"]
    cols = ["segment", "tam_usd_low", "tam_usd_base", "tam_usd_high", "sam_usd_base", "som_usd_base"]
    out = d[cols].copy()
    total = out.drop(columns="segment").sum()
    out.loc[len(out)] = ["TOTAL", *total.values]
    return out.round(0)
