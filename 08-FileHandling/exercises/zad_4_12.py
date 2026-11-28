from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

import csv

GENRE_FILES = {
    "Fantasy": "books_fantasy.txt",
    "Historical": "books_historical.txt",
    "Romance": "books_romance.txt",
    "Classic": "books_classic.txt",
}


def read_books(file_name):
    with open(file_name, "r", encoding="utf-8", newline="") as file:
        return list(csv.DictReader(file))


def books_by_genre(books, genre):
    return [book for book in books if book["Genre"] == genre]


def save_books(books, file_name):
    with open(file_name, "w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=["Title", "Author", "Genre", "Year"])
        writer.writeheader()
        writer.writerows(books)


def main():
    books = read_books(BASE_DIR / "books.csv")
    for genre, name in GENRE_FILES.items():
        selected = books_by_genre(books, genre)
        save_books(selected, BASE_DIR / name)
        print(f"{genre}: {len(selected)} books -> {name}")

if __name__ == "__main__":
    main()
