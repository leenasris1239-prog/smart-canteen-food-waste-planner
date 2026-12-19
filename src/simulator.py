from src.decision_engine import evaluate_policy

def compare_policies(recommendations, demand, unit_food_cost, shortage_penalty, selling_price):
    rows = {}
    for name,key in [
        ("Rolling Average","rolling_average_policy"),
        ("ML Median","ml_median_policy"),
        ("Cost Sensitive","cost_sensitive_policy")
    ]:
        rows[name] = evaluate_policy(
            recommendations[key], demand, unit_food_cost, shortage_penalty, selling_price
        )
    return rows
