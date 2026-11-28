from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

from itertools import islice


def print_pages(file_name):
    with open(file_name, "r", encoding="utf-8") as file:
        while True:
            lines = list(islice(file, 5))
            if not lines:
                break
            for line in lines:
                print(line, end="")
            if not lines[-1].endswith("\n"):
                print()
            input("Press Enter key...")

if __name__ == "__main__":
    print_pages(BASE_DIR / "it_company.csv")
