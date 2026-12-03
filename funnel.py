"""Awareness -> consideration -> use -> advocacy funnel and NPS by vendor."""
import pandas as pd
from .config import VENDORS


def funnel(df: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for v in VENDORS:
        if f"aware_{v}" not in df:
            continue
        n = len(df)
        aware, cons, use = df[f"aware_{v}"].sum(), df[f"consider_{v}"].sum(), df[f"use_{v}"].sum()
        nps = df[f"nps_{v}"].dropna()
        score = (((nps >= 9).mean() - (nps <= 6).mean()) * 100) if len(nps) else float("nan")
        rows.append({"vendor": v, "awareness": aware / n, "consideration": cons / n, "usage": use / n,
                     "aware_to_consider": cons / aware if aware else 0, "consider_to_use": use / cons if cons else 0,
                     "nps": round(score, 1), "n_users": len(nps)})
    return pd.DataFrame(rows).round(3)
