from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

import csv

if __name__ == "__main__":
    print("GRAPHIC DESIGNERS")
    print("=================")
    with open(BASE_DIR / "it_company.csv", "r", encoding="utf-8", newline="") as file:
        for employee in csv.DictReader(file):
            if employee["Job Title"] == "Graphic Designer":
                print(f'{employee["First Name"]} {employee["Last Name"]},{employee["Email"]}')
