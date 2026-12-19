import pandas as pd
from src.preprocessing import clean_and_validate

def audit_csv(path):
    return clean_and_validate(pd.read_csv(path))

def reconciliation_summary(df):
    checked = clean_and_validate(df)
    return {
        "records": int(len(checked)),
        "reconciled": int(checked.reconciliation_ok.sum()),
        "mismatches": int((~checked.reconciliation_ok).sum()),
        "stockout_records": int(checked.stockout_flag.sum()),
        "censored_demand_note": "For stock-out records, observed sales are a lower bound, not unconstrained demand."
    }
