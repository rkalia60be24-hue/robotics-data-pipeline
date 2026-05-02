from fastapi import FastAPI
import json
import os

app = FastAPI()

DATA_FILE = "data.json"
LOG_FILE = "logs.txt"


@app.get("/")
def home():
    return {"message": "Pipeline running"}


@app.post("/ingest")
def ingest_data(data: dict):

    # 🔥 Processing logic (data transformation)
    if data["temperature"] > 70:
        data["alert"] = "HIGH"
    elif data["temperature"] < 30:
        data["alert"] = "LOW"
    else:
        data["alert"] = "NORMAL"

    # 📦 Create file if not exists
    if not os.path.exists(DATA_FILE):
        with open(DATA_FILE, "w") as f:
            json.dump([], f)

    # 📖 Read existing data
    with open(DATA_FILE, "r") as f:
        existing_data = json.load(f)

    # ➕ Add new data
    existing_data.append(data)

    # 💾 Save back
    with open(DATA_FILE, "w") as f:
        json.dump(existing_data, f)

    # 📝 Logging (NEW)
    with open(LOG_FILE, "a") as log:
        log.write(f"Received data: {data}\n")

    return {"status": "data stored"}


@app.get("/data")
def get_data():
    if not os.path.exists(DATA_FILE):
        return []

    with open(DATA_FILE, "r") as f:
        return json.load(f)


# 🔍 Filter by alert level
@app.get("/data/alert/{level}")
def get_by_alert(level: str):
    if not os.path.exists(DATA_FILE):
        return []

    with open(DATA_FILE, "r") as f:
        data = json.load(f)

    return [d for d in data if d.get("alert") == level.upper()]


# 🔍 Filter by sensor ID
@app.get("/data/sensor/{sensor_id}")
def get_by_sensor(sensor_id: int):
    if not os.path.exists(DATA_FILE):
        return []

    with open(DATA_FILE, "r") as f:
        data = json.load(f)

    return [d for d in data if d["sensor_id"] == sensor_id]