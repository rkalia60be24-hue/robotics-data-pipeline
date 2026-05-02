import requests
import random
import time

while True:
    data = {
        "sensor_id": random.randint(1, 5),
        "temperature": round(random.uniform(20, 80), 2),
        "status": "running"
    }

    try:
        response = requests.post(
            "http://127.0.0.1:8000/ingest",
            json=data
        )
        print("Sent:", data)
    except:
        print("Error sending data")

    time.sleep(2)