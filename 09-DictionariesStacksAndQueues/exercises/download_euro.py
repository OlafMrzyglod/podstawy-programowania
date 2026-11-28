from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

import json
from urllib.request import Request, urlopen

URL = "https://api.nbp.pl/api/exchangerates/rates/c/eur/last/10/?format=json"


def main():
    request = Request(URL, headers={"Accept": "application/json", "User-Agent": "Python exercise"})
    with urlopen(request, timeout=30) as response:
        data = json.load(response)
    if data.get("table") != "C" or data.get("code") != "EUR" or len(data.get("rates", [])) != 10:
        raise ValueError("Unexpected NBP response")
    with open(BASE_DIR / "euro.json", "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=4)
    print("Saved euro.json")


if __name__ == "__main__":
    main()
