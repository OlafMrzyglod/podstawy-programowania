from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

import json
import math


def input_paid():
    while True:
        answer = input("Paid? (yes/no): ").strip().lower()
        if answer in ("yes", "y", "tak", "t"):
            return True
        if answer in ("no", "n", "nie"):
            return False
        print("Enter yes or no")

if __name__ == "__main__":
    product = {}
    product["name"] = input("Product name: ")
    price = float(input("Price: "))
    if not math.isfinite(price) or price < 0:
        raise ValueError("Price must be finite and nonnegative")
    product["price"] = round(price, 2)
    product["paid"] = input_paid()
    with open(BASE_DIR / "product.json", "w", encoding="utf-8") as file:
        json.dump(product, file, ensure_ascii=False, indent=4, allow_nan=False)
    print("Saved product.json")
