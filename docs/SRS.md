# Software Requirements Specification
## Smart Canteen Food Waste Planner | ML-05

### 1. Purpose
Estimate next-service demand for menu items and recommend preparation quantities while making waste and shortage trade-offs explicit.

### 2. Stakeholders
Canteen manager (decision user), student development team, mentor/evaluator.

### 3. Scope
Item-level demand forecasting, inventory reconciliation, stock-out censoring flags, three-policy decision simulation, uncertainty estimates, and manager override logging.

### 4. Exclusions
No automated food-safety decisions, procurement automation, payment processing, or claim that synthetic records are real observations.

### 5. Data schema
See `data/data_dictionary.csv`. Core fields include service_date, meal_slot, item_id, units_prepared, units_sold, leftover_units, other_disposal_units, event_flag, day_type, stockout_flag and simulation-only actual_demand.

### 6. Functional requirements
- FR-01: Check prepared = sold + leftover + other documented disposal; flag discrepancies.
- FR-02: Build rolling baseline and candidate Random Forest model with chronological split.
- FR-03: Surface forecast interval, capacity and shelf-life assumptions; preserve stock-out censoring.
- FR-04: Compare rolling average, ML central forecast and cost-sensitive quantile policies.
- FR-05: Show per-item forecast estimates and allow reasoned manager override logging.

### 7. Non-functional requirements
- NFR-01: Never automate food-safety decisions or ignore shelf-life constraints.
- NFR-02: Declare cost assumptions and evaluation horizon.
- NFR-03: Allow event/closure scenario correction.

### 8. Model and evaluation
Chronological 70/15/15 date split. Censored stock-out records are excluded from ordinary training because sales are lower bounds, not full demand. Metrics: MAE, RMSE, WAPE. Synthetic ground truth is used only for controlled benchmark evaluation.

### 9. Risks and limitations
Synthetic patterns may not represent the user's campus. Excluding censored observations may bias training toward lower-demand cases. Results must be re-evaluated on approved real observations and mentor holdout data.
