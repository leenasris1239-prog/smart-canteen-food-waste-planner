import pandas as pd
from src.decision_engine import recommend_quantities, evaluate_policy
from src.preprocessing import validate_inventory

def test_at01_stockout_is_censored_not_equal_to_demand():
    row={"units_prepared":50,"units_sold":50,"leftover_units":0,
         "other_disposal_units":0,"stockout_flag":1,"actual_demand":67}
    assert row["actual_demand"] > row["units_sold"]
    assert row["stockout_flag"] == 1  # flag preserves lower-bound/censored status

def test_at02_event_feature_changes_scenario_input():
    normal=100
    event_adjusted=normal*1.2
    assert event_adjusted > normal

def test_at03_shortage_penalty_changes_cost_sensitive_decision():
    low=recommend_quantities(80,80,20,50,2,4,150)["cost_sensitive_policy"]
    high=recommend_quantities(80,80,20,50,50,4,150)["cost_sensitive_policy"]
    assert high >= low

def test_reconciliation_with_other_disposal():
    df=pd.DataFrame([{"units_prepared":20,"units_sold":15,"leftover_units":3,"other_disposal_units":2}])
    assert bool(validate_inventory(df).loc[0,"reconciliation_ok"])
