import os, json, time, random

os.makedirs("stream_data/input", exist_ok=True)

def generate_data():
    i = 0
    while True:
        message = {
            "sensor_id": i % 5,
            "temperature": round(random.uniform(18, 35), 2),
            "humidity": round(random.uniform(40, 80), 2),
            "timestamp": time.time()
        }
        file_path = f"stream_data/input/data_{i}.json"
        with open(file_path, "w") as f:
            json.dump(message, f)
        print(f"Generated: {file_path}")
        i += 1
        time.sleep(2)

if __name__ == "__main__":
    generate_data()
