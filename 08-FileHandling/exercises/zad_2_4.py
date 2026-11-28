from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent



if __name__ == "__main__":
    with open(BASE_DIR / "it_company.csv", "r", encoding="utf-8") as employees:
        with open(BASE_DIR / "software_engineer.txt", "w", encoding="utf-8") as selected:
            for line in employees:
                if "Software Engineer" in line:
                    selected.write(line)
    print("Saved software_engineer.txt")
