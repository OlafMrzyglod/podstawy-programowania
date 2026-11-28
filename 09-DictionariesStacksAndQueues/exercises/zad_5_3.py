from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent



if __name__ == "__main__":
    translations = {'computer': 'komputer', 'mouse': 'myszka', 'keyboard': 'klawiatura', 'printer': 'drukarka'}
    word = input("English word: ").strip().lower()
    print(translations.get(word, "Translation unavailable"))
