from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

def read_from_file(name):
    with open(name, "r", encoding="utf-8") as file:
        return file.read()

if __name__ == "__main__":
    file_lines = read_from_file(BASE_DIR / "car_park.txt").splitlines()
    total = 0
    for line in file_lines:
        total += int(line)
    print("Total cars parked:", total)
