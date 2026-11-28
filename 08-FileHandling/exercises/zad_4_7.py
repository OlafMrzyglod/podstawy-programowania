from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

import re


def count_vowels(text):
    return len(re.findall(r"[aeiouyąęó]", text, flags=re.IGNORECASE))

if __name__ == "__main__":
    text = input("Enter text: ")
    print("Number of vowels:", count_vowels(text))
