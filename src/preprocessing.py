import pandas as pd

REQUIRED = ["service_date","meal_slot","item_id","units_prepared","units_sold",
            "leftover_units","other_disposal_units","stockout_flag"]

def validate_inventory(df: pd.DataFrame) -> pd.DataFrame:
    out = df.copy()
    for col in ["units_prepared","units_sold","leftover_units","other_disposal_units"]:
        out[col] = pd.to_numeric(out[col], errors="coerce")
    out["reconciliation_expected"] = (
        out["units_sold"] + out["leftover_units"] + out["other_disposal_units"]
    )
    out["reconciliation_ok"] = (
        out["units_prepared"].notna() &
        out["reconciliation_expected"].notna() &
        (out["units_prepared"] == out["reconciliation_expected"])
    )
    out["reconciliation_difference"] = out["units_prepared"] - out["reconciliation_expected"]
    return out

def clean_and_validate(df: pd.DataFrame):
    missing_columns = sorted(set(REQUIRED)-set(df.columns))
    if missing_columns:
        raise ValueError(f"Missing required columns: {missing_columns}")
    out = df.copy()
    out["service_date"] = pd.to_datetime(out["service_date"], errors="coerce")
    out["stockout_flag"] = out["stockout_flag"].fillna(0).astype(int)
    out = validate_inventory(out)
    out["negative_quantity"] = (
        (out[["units_prepared","units_sold","leftover_units","other_disposal_units"]] < 0)
        .any(axis=1)
    )
    out["duplicate_key"] = out.duplicated(["service_date","meal_slot","item_id"], keep=False)
    return out

def make_model_frame(df: pd.DataFrame, include_target=True):
    """Create leakage-safe lag features. Target is actual_demand for synthetic evaluation,
    but actual_demand is never included among predictors."""
    d = df.copy()
    d["service_date"] = pd.to_datetime(d["service_date"])
    d = d.sort_values(["item_id","service_date"]).reset_index(drop=True)
    d["day_of_week"] = d["service_date"].dt.dayofweek
    d["is_weekend"] = (d["day_of_week"] >= 5).astype(int)
    # For synthetic benchmark only, lags are based on ground truth history.
    # In deployment, use completed historical observed records with censoring flags.
    d["lag_7"] = d.groupby("item_id")["actual_demand"].shift(7)
    d["rolling_mean_7"] = d.groupby("item_id")["actual_demand"].transform(
        lambda s: s.shift(1).rolling(7, min_periods=3).mean()
    )
    d["target"] = d["actual_demand"] if include_target else pd.NA
    return d.dropna(subset=["lag_7","rolling_mean_7"]).reset_index(drop=True)
