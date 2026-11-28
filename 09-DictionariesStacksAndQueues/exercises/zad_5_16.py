from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

import json

if __name__ == "__main__":
    with open(BASE_DIR / "computer.json", "r", encoding="utf-8") as file:
        data = json.load(file)
    for key, value in data.items():
        print(key, ":", value)
