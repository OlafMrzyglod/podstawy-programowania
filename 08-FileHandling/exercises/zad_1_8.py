from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent



if __name__ == "__main__":
    word_count = 0
    with open(BASE_DIR / "pets.txt", "r", encoding="utf-8") as file:
        for line in file:
            print(line, end="")
            word_count += len(line.split())
    print(f"\nNumber of words: {word_count}")
