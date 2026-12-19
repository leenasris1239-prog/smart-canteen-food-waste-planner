import joblib
import pandas as pd
from src.config import MODEL_DIR
from src.modeling import CAT, NUM

def load_model():
    path = MODEL_DIR/"demand_model.joblib"
    if not path.exists():
        raise FileNotFoundError("Model not found. Run: python -m src.train_model")
    return joblib.load(path)["pipeline"]

def forecast_item(model, row):
    frame = pd.DataFrame([row])[CAT+NUM]
    return max(0.0, float(model.predict(frame)[0]))
