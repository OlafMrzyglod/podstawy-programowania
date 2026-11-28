from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

import re
from decimal import Decimal


def shopping_total(email):
    pattern = r"€\s*([0-9]+(?:[.,][0-9]{1,2})?)"
    amounts = re.findall(pattern, email)
    total = Decimal("0")
    for amount in amounts:
        total += Decimal(amount.replace(",", "."))
    return total

if __name__ == "__main__":
    with open(BASE_DIR / "report.txt", "r", encoding="utf-8") as file:
        email = file.read()
    print(f"Total purchases: €{shopping_total(email):.2f}")
