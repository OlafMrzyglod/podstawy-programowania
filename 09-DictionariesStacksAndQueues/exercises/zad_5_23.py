from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

import json


def print_rates(data):
    print(f'{"Date":16}{"Buying Rate":16}{"Selling Rate"}')
    print("=" * 48)
    for rate in data["rates"]:
        print(f'{rate["effectiveDate"]:16}{rate["bid"]:<16.4f}{rate["ask"]:.4f}')

if __name__ == "__main__":
    with open(BASE_DIR / "euro.json", "r", encoding="utf-8") as file:
        data = json.load(file)
    print_rates(data)
