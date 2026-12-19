from pathlib import Path
from datetime import datetime, timezone
import pandas as pd

def save_override(item_id, original_quantity, override_quantity, reason, path=None):
    if not str(reason).strip():
        raise ValueError("A reason is required for a manager override.")
    if int(override_quantity) < 0:
        raise ValueError("Override quantity cannot be negative.")
    path = Path(path) if path else Path(__file__).resolve().parents[1]/"results"/"manager_overrides.csv"
    path.parent.mkdir(parents=True, exist_ok=True)
    row = pd.DataFrame([{
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "item_id": item_id,
        "original_quantity": int(original_quantity),
        "override_quantity": int(override_quantity),
        "reason": reason.strip(),
        "quantity_difference": int(override_quantity)-int(original_quantity)
    }])
    row.to_csv(path, mode="a", header=not path.exists(), index=False)
    return path
