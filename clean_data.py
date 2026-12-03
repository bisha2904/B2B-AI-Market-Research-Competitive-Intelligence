"""Quality filters: speeders, failed attention checks, straight-lining, duplicates."""
import pandas as pd
from .config import IMPORTANCE


def clean(df: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    d = df.copy()
    flags = pd.DataFrame(index=d.index)
    med = d["duration_sec"].median()
    flags["speeder"] = d["duration_sec"] < 0.4 * med
    flags["failed_attention"] = d["attention_check"] == 0
    imp = d[[f"imp_{a}" for a in IMPORTANCE if f"imp_{a}" in d]]
    flags["straightliner"] = imp.nunique(axis=1) == 1 if not imp.empty else False
    flags["duplicate"] = d.duplicated(subset=[c for c in d.columns if c != "respondent_id"], keep="first")
    flags["any_flag"] = flags.any(axis=1)
    return d[~flags["any_flag"]].reset_index(drop=True), flags.assign(respondent_id=d["respondent_id"])
