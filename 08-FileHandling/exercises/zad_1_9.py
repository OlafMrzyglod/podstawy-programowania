from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent



if __name__ == "__main__":
    job_title = "Software Engineer"
    with open(BASE_DIR / "it_company.csv", "r", encoding="utf-8") as file:
        counter = 1
        for line in file:
            if job_title in line:
                print(f"{counter}. {line.rstrip()}")
                counter += 1
