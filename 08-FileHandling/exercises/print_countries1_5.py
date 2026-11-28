from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent



if __name__ == "__main__":
    with open(BASE_DIR / "countries.txt", "r", encoding="utf-8") as file:
        for number, line in enumerate(file, 1):
            print(f"{number}. {line.rstrip()}")
