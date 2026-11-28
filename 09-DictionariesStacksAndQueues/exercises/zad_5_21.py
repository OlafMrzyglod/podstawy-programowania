from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

import json

if __name__ == "__main__":
    favourite = {"title": "Inception", "type": "movie", "director": "Christopher Nolan",
                 "year": 2010, "genre": "Science fiction", "lead_actor": "Leonardo DiCaprio"}
    with open(BASE_DIR / "favourite.json", "w", encoding="utf-8") as file:
        json.dump(favourite, file, ensure_ascii=False, indent=4)
    print("Saved favourite.json")
