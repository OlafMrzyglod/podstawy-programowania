from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

import json

if __name__ == "__main__":
    with open(BASE_DIR / "dogs.json", "r", encoding="utf-8") as file:
        dogs = json.load(file)
    for dog in dogs:
        if dog["age"] < 5:
            for key, value in dog.items():
                print(f"{key}: {value}")
            print()
