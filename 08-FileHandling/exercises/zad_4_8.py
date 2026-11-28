from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

import re


def four_character_extension(name):
    return re.search(r"\.[^.\s]{4}$", name) is not None

if __name__ == "__main__":
    with open(BASE_DIR / "files.txt", "r", encoding="utf-8") as file:
        for line in file:
            name = line.strip()
            if four_character_extension(name):
                print(name)
