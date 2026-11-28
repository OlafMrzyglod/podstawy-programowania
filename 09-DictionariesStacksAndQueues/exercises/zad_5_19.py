from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

import json
from decimal import Decimal


def reservation_value(reservation):
    return reservation["nights"] * Decimal(str(reservation["price_per_night"]))


def reservation_summary(reservations):
    summary = {"rooms": len({r["room_number"] for r in reservations}),
               "paid_count": 0, "unpaid_count": 0,
               "paid_total": Decimal("0"), "unpaid_total": Decimal("0")}
    for reservation in reservations:
        if reservation["paid"]:
            summary["paid_count"] += 1
            summary["paid_total"] += reservation_value(reservation)
        else:
            summary["unpaid_count"] += 1
            summary["unpaid_total"] += reservation_value(reservation)
    return summary


def print_summary(summary):
    print("Number of rooms:", summary["rooms"])
    print("Number of paid reservations:", summary["paid_count"])
    print("Number of unpaid reservations:", summary["unpaid_count"])
    print(f'Total value of paid reservations: {summary["paid_total"]:.2f}')
    print(f'Total value of unpaid reservations: {summary["unpaid_total"]:.2f}')

if __name__ == "__main__":
    with open(BASE_DIR / "reservations.json", "r", encoding="utf-8") as file:
        data = json.load(file)
    print_summary(reservation_summary(data["reservations"]))
