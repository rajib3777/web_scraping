import json
import time

def wait(sec=1):
    time.sleep(sec)

def save_json(data, filename="output/subaru_data.json"):
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)
    print(f"\n Saved: {filename}")

