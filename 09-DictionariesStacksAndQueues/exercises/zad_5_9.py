from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

import csv


def count_vehicles(province_file, vehicle_file):
    with open(province_file, "r", encoding="utf-8-sig", newline="") as file:
        provinces = {row["Letter"]: row["Name"] for row in csv.DictReader(file)}
    counts = {letter: 0 for letter in provinces}
    unknown = 0
    with open(vehicle_file, "r", encoding="utf-8") as file:
        for line in file:
            plate = line.strip().upper()
            if not plate:
                continue
            if plate[0] in counts:
                counts[plate[0]] += 1
            else:
                unknown += 1
    return provinces, counts, unknown

if __name__ == "__main__":
    provinces, counts, unknown = count_vehicles(BASE_DIR / "province.csv", BASE_DIR / "vehicle.txt")
    for letter, name in provinces.items():
        print(f"{name}: {counts[letter]}")
    print("Total:", sum(counts.values()))
    if unknown:
        print("Unknown province:", unknown)
