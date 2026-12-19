import numpy as np

def critical_fractile(underage_cost: float, overage_cost: float) -> float:
    if underage_cost < 0 or overage_cost < 0:
        raise ValueError("Costs cannot be negative.")
    if underage_cost + overage_cost == 0:
        return 0.5
    return float(underage_cost/(underage_cost+overage_cost))

def recommend_quantities(forecast: float, historical_baseline: float,
                         unit_food_cost: float, selling_price: float,
                         shortage_penalty: float, shelf_life_hours: float,
                         capacity: int, residuals=None):
    values = [forecast,historical_baseline,unit_food_cost,selling_price,
              shortage_penalty,shelf_life_hours,capacity]
    if any(v is None for v in values) or min(values) < 0:
        raise ValueError("Inputs must be non-negative.")
    # Transparent decision assumptions:
    # Overage = unrecovered food cost; underage = contribution margin + stated penalty.
    overage = float(unit_food_cost)
    underage = float(max(selling_price-unit_food_cost, 0) + shortage_penalty)
    q = critical_fractile(underage, overage)
    residuals = np.asarray(residuals if residuals is not None else [-10,-5,0,4,8,12], dtype=float)
    residuals = residuals[np.isfinite(residuals)]
    if len(residuals) < 3:
        residuals = np.array([-10,-5,0,4,8,12], dtype=float)
    lower = max(0.0, float(forecast + np.quantile(residuals, 0.10)))
    upper = max(lower, float(forecast + np.quantile(residuals, 0.90)))
    cost_sensitive = float(forecast + np.quantile(residuals, q))
    cap = int(capacity)
    shelf_life_cap = cap  # shelf life is displayed as a constraint; no invented conversion to quantity.
    def clamp(x):
        return int(np.clip(round(x), 0, min(cap, shelf_life_cap)))
    return {
        "rolling_average_policy": clamp(historical_baseline),
        "ml_median_policy": clamp(forecast),
        "cost_sensitive_policy": clamp(cost_sensitive),
        "forecast_lower": round(lower,1),
        "forecast_central": round(float(forecast),1),
        "forecast_upper": round(upper,1),
        "critical_fractile": round(q,3),
        "underage_cost_per_unit": round(underage,2),
        "overage_cost_per_unit": round(overage,2),
        "shelf_life_hours": float(shelf_life_hours),
        "capacity_limit": cap,
        "assumption": "Shelf-life hours are surfaced for manager review; no food-safety judgement is automated."
    }

def evaluate_policy(quantity: int, demand: float, unit_food_cost: float,
                    shortage_penalty: float, selling_price: float):
    if min(quantity,demand,unit_food_cost,shortage_penalty,selling_price) < 0:
        raise ValueError("Inputs must be non-negative.")
    leftover = max(quantity-demand, 0)
    shortage = max(demand-quantity, 0)
    waste_cost = leftover*unit_food_cost
    lost_sales_cost = shortage*(max(selling_price-unit_food_cost,0)+shortage_penalty)
    return {
        "quantity": int(quantity),
        "expected_leftover_units": round(leftover,2),
        "expected_shortage_units": round(shortage,2),
        "waste_cost": round(waste_cost,2),
        "lost_sales_cost": round(lost_sales_cost,2),
        "total_cost": round(waste_cost+lost_sales_cost,2)
    }
