from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent



if __name__ == "__main__":
    with open(BASE_DIR / "healthy_lifestyle.txt", "r", encoding="utf-8", newline="") as file:
        content = file.read()
    with open(BASE_DIR / "copy_healthy_lifestyle.txt", "w", encoding="utf-8", newline="") as file:
        file.write(content)
    print("Saved copy_healthy_lifestyle.txt")
