"""Optional FastAPI service. Run from repository root: uvicorn src.api:app --reload."""
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from src.forecasting import load_model, forecast_item
from src.decision_engine import recommend_quantities
from src.config import ITEMS

app = FastAPI(title="Smart Canteen ML API", version="1.0.0")
app.add_middleware(
    CORSMiddleware, allow_origins=["*"], allow_credentials=False,
    allow_methods=["*"], allow_headers=["*"]
)

class Scenario(BaseModel):
    item_id: str
    day_of_week: int = Field(ge=0, le=6)
    event_flag: int = Field(default=0, ge=0, le=1)
    exam_flag: int = Field(default=0, ge=0, le=1)
    weather_condition: str = "Sunny"
    temperature_c: float = 30
    lag_7: float = Field(ge=0)
    rolling_mean_7: float = Field(ge=0)
    shortage_penalty: float = Field(ge=0)
    unit_food_cost: float = Field(ge=0)
    selling_price: float = Field(ge=0)

@app.get("/api/health")
def health():
    return {"status":"ok","service":"smart-canteen-ml-api"}

@app.get("/api/items")
def items():
    return ITEMS

@app.post("/api/forecast")
def forecast(payload: Scenario):
    try:
        item = next(i for i in ITEMS if i["item_id"] == payload.item_id)
        model = load_model()
        row = {
            "item_id":item["item_id"],"meal_slot":item["meal_slot"],
            "day_of_week":payload.day_of_week,"is_weekend":int(payload.day_of_week>=5),
            "event_flag":payload.event_flag,"exam_flag":payload.exam_flag,
            "weather_condition":payload.weather_condition,
            "temperature_c":payload.temperature_c,"lag_7":payload.lag_7,
            "rolling_mean_7":payload.rolling_mean_7
        }
        prediction = forecast_item(model,row)
        rec = recommend_quantities(
            prediction,payload.rolling_mean_7,payload.unit_food_cost,
            payload.selling_price,payload.shortage_penalty,
            item["shelf_life_hours"],item["capacity"]
        )
        return {"forecast":round(prediction,2),"recommendations":rec}
    except StopIteration:
        raise HTTPException(404,"Unknown item_id")
    except FileNotFoundError as e:
        raise HTTPException(503,str(e))
