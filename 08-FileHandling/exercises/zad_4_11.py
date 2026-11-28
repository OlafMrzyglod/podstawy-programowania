from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent



if __name__ == "__main__":
    with open(BASE_DIR / "powers.txt", "w", encoding="utf-8") as file:
        for number in range(1, 101):
            line = f"{number},{number ** 2},{number ** 3}"
            print(line)
            file.write(line + "\n")
