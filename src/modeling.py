import json
import joblib
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder
from src.config import FEATURES, MODEL_DIR, RESULTS_DIR
from src.preprocessing import make_model_frame

CAT = ["item_id","meal_slot","weather_condition"]
NUM = ["day_of_week","is_weekend","event_flag","exam_flag","temperature_c","lag_7","rolling_mean_7"]

def wape(y_true, y_pred):
    denom = np.sum(np.abs(y_true))
    return float(np.sum(np.abs(np.asarray(y_true)-np.asarray(y_pred))) / denom) if denom else 0.0

def train_and_evaluate(df: pd.DataFrame):
    frame = make_model_frame(df)
    frame = frame.sort_values("service_date")
    unique_dates = sorted(frame["service_date"].unique())
    train_end = unique_dates[int(len(unique_dates)*0.70)]
    valid_end = unique_dates[int(len(unique_dates)*0.85)]
    train = frame[frame.service_date <= train_end]
    valid = frame[(frame.service_date > train_end) & (frame.service_date <= valid_end)]
    test = frame[frame.service_date > valid_end]
    # Exclude censored training records: observed sales are only a lower bound.
    # Synthetic actual_demand is retained solely as controlled evaluation ground truth.
    train = train[train.stockout_flag == 0]
    if train.empty or valid.empty or test.empty:
        raise ValueError("Insufficient data after chronological split and censoring exclusion.")
    pre = ColumnTransformer([
        ("cat", OneHotEncoder(handle_unknown="ignore"), CAT),
        ("num", "passthrough", NUM)
    ])
    model = Pipeline([
        ("preprocess", pre),
        ("regressor", RandomForestRegressor(
            n_estimators=250, min_samples_leaf=2, max_features=0.9,
            random_state=42, n_jobs=-1
        ))
    ])
    model.fit(train[CAT+NUM], train["target"])
    pred = np.maximum(0, model.predict(test[CAT+NUM]))
    baseline = np.maximum(0, test["rolling_mean_7"].to_numpy())
    y = test["target"].to_numpy()
    metrics = {
        "train_start": str(train.service_date.min().date()),
        "train_end": str(train.service_date.max().date()),
        "validation_end": str(valid.service_date.max().date()),
        "test_start": str(test.service_date.min().date()),
        "test_end": str(test.service_date.max().date()),
        "train_rows_after_censor_exclusion": int(len(train)),
        "test_rows": int(len(test)),
        "baseline_MAE": float(mean_absolute_error(y, baseline)),
        "model_MAE": float(mean_absolute_error(y, pred)),
        "baseline_RMSE": float(np.sqrt(mean_squared_error(y, baseline))),
        "model_RMSE": float(np.sqrt(mean_squared_error(y, pred))),
        "baseline_WAPE": wape(y, baseline),
        "model_WAPE": wape(y, pred),
        "model_version": "rf-1.0.0",
        "data_note": "Synthetic benchmark. Test ground truth is simulation-only actual_demand."
    }
    results = test[["service_date","item_id","item_name","target","stockout_flag"]].copy()
    results["baseline_prediction"] = baseline
    results["ml_prediction"] = pred
    results["absolute_error"] = np.abs(y-pred)
    MODEL_DIR.mkdir(exist_ok=True, parents=True)
    RESULTS_DIR.mkdir(exist_ok=True, parents=True)
    joblib.dump({"pipeline":model,"features":CAT+NUM,"version":"rf-1.0.0"}, MODEL_DIR/"demand_model.joblib")
    results.to_csv(RESULTS_DIR/"holdout_predictions.csv", index=False)
    pd.DataFrame([metrics]).to_csv(RESULTS_DIR/"model_metrics.csv", index=False)
    (RESULTS_DIR/"model_metrics.json").write_text(json.dumps(metrics, indent=2))
    return model, metrics, results

def predict_from_row(model, row: dict):
    X = pd.DataFrame([row])[CAT+NUM]
    return float(max(0, model.predict(X)[0]))
