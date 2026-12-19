from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"
MODEL_DIR = ROOT / "models"
RESULTS_DIR = ROOT / "results"
ITEMS = [
    {"item_id":"I01","item_name":"Idli","meal_slot":"Breakfast","selling_price":25,"unit_food_cost":9,"shortage_penalty":12,"shelf_life_hours":4,"capacity":180},
    {"item_id":"I02","item_name":"Masala Dosa","meal_slot":"Breakfast","selling_price":55,"unit_food_cost":22,"shortage_penalty":20,"shelf_life_hours":3,"capacity":130},
    {"item_id":"I03","item_name":"Pongal","meal_slot":"Breakfast","selling_price":35,"unit_food_cost":14,"shortage_penalty":13,"shelf_life_hours":4,"capacity":120},
    {"item_id":"I04","item_name":"Veg Meals","meal_slot":"Lunch","selling_price":85,"unit_food_cost":42,"shortage_penalty":30,"shelf_life_hours":3,"capacity":150},
    {"item_id":"I05","item_name":"Chicken Rice","meal_slot":"Lunch","selling_price":100,"unit_food_cost":52,"shortage_penalty":38,"shelf_life_hours":3,"capacity":120},
    {"item_id":"I06","item_name":"Lemon Rice","meal_slot":"Lunch","selling_price":55,"unit_food_cost":22,"shortage_penalty":18,"shelf_life_hours":4,"capacity":130},
    {"item_id":"I07","item_name":"Poori","meal_slot":"Breakfast","selling_price":40,"unit_food_cost":16,"shortage_penalty":15,"shelf_life_hours":3,"capacity":120},
    {"item_id":"I08","item_name":"Sambar Rice","meal_slot":"Lunch","selling_price":60,"unit_food_cost":25,"shortage_penalty":20,"shelf_life_hours":4,"capacity":130},
    {"item_id":"I09","item_name":"Sandwich","meal_slot":"Evening","selling_price":45,"unit_food_cost":18,"shortage_penalty":16,"shelf_life_hours":5,"capacity":100},
    {"item_id":"I10","item_name":"Veg Puff","meal_slot":"Evening","selling_price":25,"unit_food_cost":10,"shortage_penalty":10,"shelf_life_hours":8,"capacity":140},
    {"item_id":"I11","item_name":"Tea","meal_slot":"All Day","selling_price":12,"unit_food_cost":4,"shortage_penalty":6,"shelf_life_hours":2,"capacity":220},
    {"item_id":"I12","item_name":"Fresh Juice","meal_slot":"Evening","selling_price":35,"unit_food_cost":15,"shortage_penalty":12,"shelf_life_hours":2,"capacity":90},
]
FEATURES = [
    "item_id", "meal_slot", "day_of_week", "is_weekend", "event_flag",
    "exam_flag", "weather_condition", "temperature_c", "lag_7",
    "rolling_mean_7"
]
