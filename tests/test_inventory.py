import pandas as pd
from src.preprocessing import validate_inventory

def test_inventory_reconciliation():
    df=pd.DataFrame([{"units_prepared":10,"units_sold":7,"leftover_units":2,"other_disposal_units":1}])
    out=validate_inventory(df)
    assert bool(out.loc[0,"reconciliation_ok"])

def test_inventory_mismatch_is_flagged():
    df=pd.DataFrame([{"units_prepared":10,"units_sold":7,"leftover_units":1,"other_disposal_units":0}])
    out=validate_inventory(df)
    assert not bool(out.loc[0,"reconciliation_ok"])
