"""
Data-quality rules. Each rule returns a boolean mask of BAD rows.
Bad rows are moved to data/quarantine/ instead of being silently fixed,
and every run reports how many rows each rule caught.
"""
import pandas as pd

RULES = {
    "duplicate_order_id": lambda df: df.duplicated("order_id", keep="first"),
    "missing_restaurant": lambda df: df["restaurant_id"].isna() | (df["restaurant_id"].astype(str).str.strip() == ""),
    "non_positive_order_value": lambda df: pd.to_numeric(df["order_value"], errors="coerce").fillna(-1) <= 0,
    "rating_out_of_range": lambda df: pd.to_numeric(df["rating"], errors="coerce").pipe(lambda r: r.notna() & ~r.between(1, 5)),
    "distance_out_of_range": lambda df: ~pd.to_numeric(df["distance_km"], errors="coerce").between(0, 30),
    "delivered_without_partner": lambda df: (df["status"] == "delivered") & (df["partner_id"].isna() | (df["partner_id"].astype(str) == "")),
}


def check(df: pd.DataFrame):
    """Return (clean_rows, bad_rows, counts_per_rule)."""
    bad = pd.Series(False, index=df.index)
    reasons = pd.Series("", index=df.index)
    counts = {}
    for name, rule in RULES.items():
        mask = rule(df).fillna(False).astype(bool)
        counts[name] = int(mask.sum())
        reasons = reasons.where(~mask | (reasons != ""), name)
        bad |= mask
    rejected = df[bad].assign(failed_rule=reasons[bad])
    return df[~bad].copy(), rejected, counts
