import pytest
from src.decision_engine import critical_fractile, recommend_quantities, evaluate_policy

def test_critical_fractile():
    assert critical_fractile(20,10)==pytest.approx(2/3)

def test_negative_cost_rejected():
    with pytest.raises(ValueError):
        critical_fractile(-1,10)

def test_recommendation_respects_capacity():
    r=recommend_quantities(500,400,10,30,20,3,100)
    assert r["cost_sensitive_policy"] <= 100

def test_cost_tradeoff():
    a=evaluate_policy(10,15,5,10,20)
    assert a["expected_shortage_units"]==5
    assert a["total_cost"]>0
