import json
import os
from datetime import datetime

class SugarWaterTracker:
    def __init__(self, storage_path="data/health_logs.json"):
        self.storage_path = storage_path
        os.makedirs(os.path.dirname(storage_path), exist_ok=True)
        if not os.path.exists(storage_path):
            with open(storage_path, "w") as f:
                json.dump([], f)

    def log(self, payload):
        data = {
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "sugar_level": payload.get("sugar_level"),
            "water_intake": payload.get("water_intake")
        }
        with open(self.storage_path, "r") as f:
            logs = json.load(f)
        logs.append(data)
        with open(self.storage_path, "w") as f:
            json.dump(logs, f, indent=2)

    def get_logs(self):
        with open(self.storage_path, "r") as f:
            return json.load(f)
