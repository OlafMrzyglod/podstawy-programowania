from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

import csv
from decimal import Decimal

if __name__ == "__main__":
    with open(BASE_DIR / "clothing.csv", "r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
        print(", ".join(reader.fieldnames))
        for product in reader:
            if Decimal(product["Price"]) < 60 and int(product["Stock_Quantity"]) < 40:
                print(", ".join(product.values()))
