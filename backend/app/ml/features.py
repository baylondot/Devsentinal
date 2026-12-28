import re
import numpy as np
import pandas as pd

FEATURES = ["sku","brand","promotion_next_day","lag_1","lag_7","rolling_mean_7","rolling_std_7","day_of_week"]
NUMERIC = ["promotion_next_day","lag_1","lag_7","rolling_mean_7","rolling_std_7","day_of_week"]
CATEGORICAL = ["sku","brand"]

def to_long_sales(frame):
    data = frame.copy()
    data.columns = [re.sub(r"[^A-Z0-9]+","_",str(c).upper()).strip("_") for c in data.columns]
    qty_cols = [c for c in data.columns if c.startswith("QTY_")]
    promo_cols = [c for c in data.columns if c.startswith("PROMO_")]
    if not qty_cols:
        raise ValueError("Expected UCI wide-format columns beginning with QTY_. Inspect the downloaded dataset schema.")
    promo_map = {c.replace("PROMO_",""):c for c in promo_cols}
    parts = []
    for col in qty_cols:
        key = col.replace("QTY_","")
        brand = key.split("_")[0]
        sales = pd.to_numeric(data[col],errors="coerce").fillna(0).clip(lower=0)
        promo_col = promo_map.get(key)
        promo = pd.to_numeric(data[promo_col],errors="coerce").fillna(0) if promo_col else pd.Series(0,index=data.index)
        parts.append(pd.DataFrame({
            "day_index":np.arange(len(data)), "sku":key, "brand":brand,
            "promotion":promo.to_numpy(), "sales":sales.to_numpy()
        }))
    return pd.concat(parts,ignore_index=True)

def make_supervised(long_df):
    df = long_df.sort_values(["sku","day_index"]).copy()
    group = df.groupby("sku",sort=False)
    df["lag_1"] = group["sales"].shift(0)
    df["lag_7"] = group["sales"].shift(6)
    df["rolling_mean_7"] = group["sales"].transform(lambda s:s.rolling(7,min_periods=2).mean())
    df["rolling_std_7"] = group["sales"].transform(lambda s:s.rolling(7,min_periods=2).std()).fillna(0)
    df["target"] = group["sales"].shift(-1)
    df["promotion_next_day"] = group["promotion"].shift(-1).fillna(0)
    df["day_of_week"] = df["day_index"] % 7
    return df.dropna(subset=["target","lag_7","rolling_mean_7"])[
        ["day_index"]+FEATURES+["target"]
    ].reset_index(drop=True)
