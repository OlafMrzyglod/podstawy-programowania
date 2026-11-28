# FILE HANDLING — rozwiązania

Rozpakuj cały ZIP i otwórz folder w VS Code. Przykład uruchomienia na Windows: `py zad_1_7.py`. Na macOS/Linux: `python3 zad_1_7.py`. Programy korzystają wyłącznie z biblioteki standardowej Pythona.

Pliki danych TXT/CSV są dołączone. Skrypty szukają ich obok siebie, niezależnie od bieżącego folderu terminala. Pliki wynikowe są zapisywane obok skryptów. Otwórz Rozwiazania.md, aby zobaczyć wszystkie kody w jednym miejscu.

## Numeracja

- 1.1–1.3 i 3.1 wyjaśniają podstawowe pojęcia. Plik otwarty w bloku with zostaje automatycznie zamknięty po opuszczeniu bloku.
- 1.4 — zad_1_4.py, oryginalny sposób wypisywania krajów.
- 1.5 — print_countries.py, numerowana lista na podstawie załączonego pliku.
- 2.1 — movie.py.
- 3.2 — RegexOne.md i zad_3_2.py. Gotowe wzorce sprawdzono na 103 przykładach kursu, w tym na wymaganych grupach przechwytujących. Możesz wkleić je w kursie.
- 3.3 — zad_3_3.py, wzorce do wklejenia w Regex101 i ich wyniki.
- 4.3 — read_file.py i read_file_try_except.py, przykłady z paczki. read_file.py celowo kończy się FileNotFoundError, gdy nie ma xyz.txt. Drugi program obsługuje ten wyjątek i wypisuje komunikat.
- 4.5 — emails.py i zad_4_5.py. Funkcje email_sender(), email_recipient(), email_subject(), email_body() czytają email.txt.
- 4.6 — zad_4_6.py, folder test_texts oraz Testy_plikow.md z wynikami dla trzech plików pobranych z Internetu.
- Pozostałe programy mają nazwy zad_SEKCJA_NUMER.py. Punkty odsyłające do filmów/podręcznika nie wymagają osobnego programu.

## Poprawki i przyjęte zasady

- W 1.9 poprawiono błędną nazwę it_company.txt na it_company.csv.
- W 3.3 dopasowanie wielkiej litery znajduje także nazwy miesięcy i słowa na początku zdania. Dodatkowy wzorzec Names in this sample identyfikuje Alice, John i Mike w podanym tekście. Wzorzec Whole numbers wyklucza fragmenty numerów telefonów i liczb z przecinkiem. Dla samego dopasowania dowolnych grup cyfr można użyć `\b[0-9]+\b`.
- W 3.4 kwoty sumowane są jako Decimal. Wynik to 167.00 EUR.
- W 3.5 użyto re.fullmatch, aby sprawdzać cały login i hasło. Hasło może składać się wyłącznie z liter A–Z/a–z, cyfr i podkreślenia. Polecenie nie wymaga wystąpienia każdej kategorii znaków.
- W 4.4 nagłówek CSV jest pierwszym wierszem. Program czeka po każdej porcji, także po ostatniej. Ostatnia porcja może mieć mniej niż pięć wierszy.
- W 4.5 analizowany jest prosty tekstowy e-mail z załącznika. Wyrażenia wyszukują nagłówki przed pierwszą pustą linią i obsługują kontynuacje nagłówków.
- W 4.6 ścieżki względne podane przez użytkownika odnoszą się do folderu skryptu. Program obsługuje brak pliku, problemy dostępu oraz błędne kodowanie UTF-8. Znaki obejmują spacje i końce linii.
- W 4.7 przyjęto samogłoski polskie i angielskie, wraz z y: a, e, i, o, u, y, ą, ę, ó.
- W 4.9 format wyniku to Imię Nazwisko,email zgodny z przykładem polecenia.
- W 4.12 pliki .txt zachowują format CSV z nagłówkiem. Przenoszone są wszystkie kolumny książek z czterech wskazanych gatunków.
- Zakupy są dopisywane w trybie a, więc ponowne uruchomienie zachowuje wcześniejsze wpisy. Pozostałe zadania zapisujące wyniki używają trybu w i odtwarzają zawartość pliku wynikowego.

## Sprawdzone wyniki

- 1.7 — 85 zaparkowanych samochodów.
- 1.8 — 60 słów w pets.txt.
- 1.9 i 2.4 — 14 pracowników Software Engineer.
- 3.4 — 167.00 EUR.
- 4.5 — jan.kowalski@example.com, anna.nowak@example.com, temat Report request.
- 4.9 — 11 osób Graphic Designer.
- 4.10 — produkty o ID 2, 4 i 9.
- 4.11 — 100 wierszy, ostatni 100,10000,1000000.
- 4.12 — Fantasy 2, Historical 7, Romance 3, Classic 3 książki.

W paczce są także wygenerowane pliki wynikowe. shopping_list.txt zawiera przykładowe wpisy milk i bread. Kopię healthy_lifestyle.txt sprawdzono bajt po bajcie.

## Źródła do zadań internetowych

- [Dokumentacja csv.DictReader](https://docs.python.org/3/library/csv.html) — użycie nazw kolumn i otwieranie CSV z newline="".
- [RegexOne](https://regexone.com/) — ćwiczenia, do których przygotowano wzorce.
- Adresy trzech dokumentów TXT są w Testy_plikow.md.

## Pliki programów

- `zad_1_4.py` — 1.4. To read the contents of a file, you must first open it. You can read the contents of a text file line by line, or you can read the entire contents of the file at once.
- `print_countries.py` — 1.5. Modify the program print_countries.py so that the printed list of countries is numbered. Sample result:
- `zad_1_6.py` — 1.6. The following program prints a list of countries from 'countries.txt' file. Modify the program to print a list of countries sorted alphabetically.
- `zad_1_7.py` — 1.7. The file car_park.txt contains data on the number of parked cars for the last five days. Complete the following program to calculate the total number of parked cars.
- `zad_1_8.py` — 1.8. The file pets.txt contains humorous text about animals. Write a program that prints the text and counts the number of words in the text.
- `zad_1_9.py` — 1.9. The file it_company.csv contains a list of employees. Write a program that displays only employees with the position "Software Engineer". Number the items on the printed list.
- `movie.py` — 2.1. Here's a program that writes data containing the title of a movie, its director, and the lead actor to a text file. Copy the program to the movie.py file, then run the program. Finally, open the created text file in an editor and check its contents.
- `zad_2_2.py` — 2.2. Write a program that writes a list of the Seven Wonders of the World to a text file, in alphabetical order, with each name on a separate line. Then, open the created file in the editor and check if its contents match the task.
- `zad_2_3.py` — 2.3. Write a program that copies the contents of the file 'healthy_lifestyle.txt' to the file copy_healthy_lifestyle.txt'.
- `zad_2_4.py` — 2.4. Write a program that saves data of employees employed in the position of 'Software Engineer' to the file 'software_engineer.txt'. Data is available in the file 'it_company.csv'.
- `zad_2_5.py` — 2.5. Write a program that allows you to create a shopping list. The program takes user input from the keyboard until the user enters 0. Each value taken is saved to a text file 'shopping_list.txt'.
- `zad_3_3.py` — 3.3. Copy the text below into the Regex101 online editor:
- `zad_3_4.py` — 3.4. A file report.txt contains an email with shopping report. Write a program that calculates the total value of money spent.
- `zad_3_5.py` — 3.5. Many applications require that you create an account with a username and password to use them. Often, applications specify requirements for the username and password. Write a program that checks whether a username and password entered from the keyboard meet the requirements below. Use regular expressions.
- `read_file.py` — 4.3. Odczyt nieistniejącego pliku
- `read_file_try_except.py` — 4.3. Odczyt nieistniejącego pliku
- `zad_4_4.py` — 4.4. Write a program that displays the first five lines from the it_company.csv file and then prints 'Press Enter key...' in the next line and waits for the Enter key to be pressed. The program repeats printing the next five lines from the file, waiting for the Enter key to be pressed each time.
- `emails.py` — 4.5. Funkcje odczytujące wiadomość za pomocą regex
- `zad_4_5.py` — 4.5. The file email.txt contains a raw email. Write a program that uses regular expressions to fetch and print:
- `zad_4_6.py` — 4.6. Write a program that calculates the number of lines, characters and words for any text file. The user enters the name of the file from the keyboard. Use a try-except block to avoid interrupting your program when the user enters a filename that doesn't exist. Print the result of the calculation. To check if the program is working correctly, find 3 text files on the Internet and use them to test the program.Sample result:
- `zad_4_7.py` — 4.7. Write a program that calculates the number of vowels in the text entered from the keyboard. Use regular expressions.
- `zad_4_8.py` — 4.8. The files.txt contains a list of file names. Write a program that prints only those file names whose extensions consist of exactly four characters (e.g. .html).
- `zad_4_9.py` — 4.9. Convenient processing of CSV documents is possible using the CSV module. Find on the Internet how to use this module. Then write a program that, based on the it_company.csv file, prints the first name, last name and email (in the given order, without Job Title) of people employed in the position of 'Graphic Designer'. Sample result:
- `zad_4_10.py` — 4.10. The clothing.csv contains a list of clothing in stock. Write a program that prints those products whose price is less than 60 and whose stock is less than 40.
- `zad_4_11.py` — 4.11.  Write a program that calculates, prints, and saves to a text file integers from 1 to 100 and their second and third powers. Sample result:
- `zad_4_12.py` — 4.12. The file books.csv contains a list of books. Write a program that copies the book data from a given genre to its corresponding file. Use functions to divide the program into logical parts.
- `zad_3_2.py` — 3.2. Wzorce rozwiązań RegexOne

## Kody rozwiązań

### zad_1_4.py

1.4. To read the contents of a file, you must first open it. You can read the contents of a text file line by line, or you can read the entire contents of the file at once.

```python
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent



if __name__ == "__main__":
    with open(BASE_DIR / "countries.txt", "r", encoding="utf-8") as file:
        for line in file:
            print(line, end="")
```

### print_countries.py

1.5. Modify the program print_countries.py so that the printed list of countries is numbered. Sample result:

```python
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent



if __name__ == "__main__":
    with open(BASE_DIR / "countries.txt", "r", encoding="utf-8") as file:
        for number, line in enumerate(file, 1):
            print(f"{number}. {line.rstrip()}")
```

### zad_1_6.py

1.6. The following program prints a list of countries from 'countries.txt' file. Modify the program to print a list of countries sorted alphabetically.

```python
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

def read_from_file(name):
    with open(name, "r", encoding="utf-8") as file:
        return file.read()

if __name__ == "__main__":
    file_content = read_from_file(BASE_DIR / "countries.txt")
    file_lines = file_content.splitlines()
    for line in sorted(file_lines):
        print(line)
```

### zad_1_7.py

1.7. The file car_park.txt contains data on the number of parked cars for the last five days. Complete the following program to calculate the total number of parked cars.

```python
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

def read_from_file(name):
    with open(name, "r", encoding="utf-8") as file:
        return file.read()

if __name__ == "__main__":
    file_lines = read_from_file(BASE_DIR / "car_park.txt").splitlines()
    total = 0
    for line in file_lines:
        total += int(line)
    print("Total cars parked:", total)
```

### zad_1_8.py

1.8. The file pets.txt contains humorous text about animals. Write a program that prints the text and counts the number of words in the text.

```python
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent



if __name__ == "__main__":
    word_count = 0
    with open(BASE_DIR / "pets.txt", "r", encoding="utf-8") as file:
        for line in file:
            print(line, end="")
            word_count += len(line.split())
    print(f"\nNumber of words: {word_count}")
```

### zad_1_9.py

1.9. The file it_company.csv contains a list of employees. Write a program that displays only employees with the position "Software Engineer". Number the items on the printed list.

```python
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
```

### movie.py

2.1. Here's a program that writes data containing the title of a movie, its director, and the lead actor to a text file. Copy the program to the movie.py file, then run the program. Finally, open the created text file in an editor and check its contents.

```python
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent



if __name__ == "__main__":
    movie_title = "Inception"
    director = "Christopher Nolan"
    lead_actor = "Leonardo DiCaprio"
    file_name = BASE_DIR / "movie_details.txt"
    with open(file_name, "w", encoding="utf-8") as file:
        file.write(f"Movie Title: {movie_title}\n")
        file.write(f"Director: {director}\n")
        file.write(f"Lead Actor: {lead_actor}\n")
    print(f"Movie details have been written to {file_name.name}.")
```

### zad_2_2.py

2.2. Write a program that writes a list of the Seven Wonders of the World to a text file, in alphabetical order, with each name on a separate line. Then, open the created file in the editor and check if its contents match the task.

```python
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent



if __name__ == "__main__":
    seven_wonders = ["Great Wall of China", "Petra", "Christ the Redeemer",
                     "Machu Picchu", "Chichen Itza", "Roman Colosseum", "Taj Mahal"]
    with open(BASE_DIR / "seven_wonders.txt", "w", encoding="utf-8") as file:
        for item in sorted(seven_wonders):
            file.write(item + "\n")
    print("Saved seven_wonders.txt")
```

### zad_2_3.py

2.3. Write a program that copies the contents of the file 'healthy_lifestyle.txt' to the file copy_healthy_lifestyle.txt'.

```python
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent



if __name__ == "__main__":
    with open(BASE_DIR / "healthy_lifestyle.txt", "r", encoding="utf-8", newline="") as file:
        content = file.read()
    with open(BASE_DIR / "copy_healthy_lifestyle.txt", "w", encoding="utf-8", newline="") as file:
        file.write(content)
    print("Saved copy_healthy_lifestyle.txt")
```

### zad_2_4.py

2.4. Write a program that saves data of employees employed in the position of 'Software Engineer' to the file 'software_engineer.txt'. Data is available in the file 'it_company.csv'.

```python
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent



if __name__ == "__main__":
    with open(BASE_DIR / "it_company.csv", "r", encoding="utf-8") as employees:
        with open(BASE_DIR / "software_engineer.txt", "w", encoding="utf-8") as selected:
            for line in employees:
                if "Software Engineer" in line:
                    selected.write(line)
    print("Saved software_engineer.txt")
```

### zad_2_5.py

2.5. Write a program that allows you to create a shopping list. The program takes user input from the keyboard until the user enters 0. Each value taken is saved to a text file 'shopping_list.txt'.

```python
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

def add_product(file_name, product_name):
    with open(file_name, "a", encoding="utf-8") as file:
        file.write(product_name + "\n")

if __name__ == "__main__":
    while True:
        product = input("Enter product name (0 stops): ")
        if product == "0":
            break
        add_product(BASE_DIR / "shopping_list.txt", product)
```

### zad_3_3.py

3.3. Copy the text below into the Regex101 online editor:

```python
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

import re

TEXT = 'Alice was born on March 12, 1992. Her brother, John, was born on June 5, 1988. They have a mutual friend named Mike, whose phone number is 555-123-4567. In their hometown, which has a population of 1,234 or 1,235 people, a holiday festival is held every year on December 25. Alice works in an office with 30 employees. Her phone number is 555-765-4321.'
PATTERNS = {'Dates': '\\b(?:January|February|March|April|May|June|July|August|September|October|November|December) [0-9]{1,2}, [0-9]{4}\\b', 'Phone numbers': '\\b[0-9]{3}-[0-9]{3}-[0-9]{4}\\b', 'Thousands separators': '\\b[0-9]{1,3}(?:,[0-9]{3})+\\b', 'Capitalized words': '\\b[A-Z][a-z]+\\b', 'Names in this sample': '\\b(?:Alice|John|Mike)\\b', 'Whole numbers': '(?<![\\w-])(?<![0-9],)[0-9]+(?![\\w-])(?!,[0-9])'}

if __name__ == "__main__":
    for label, pattern in PATTERNS.items():
        print(f"{label}: {re.findall(pattern, TEXT)}")
```

### zad_3_4.py

3.4. A file report.txt contains an email with shopping report. Write a program that calculates the total value of money spent.

```python
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

import re
from decimal import Decimal


def shopping_total(email):
    pattern = r"€\s*([0-9]+(?:[.,][0-9]{1,2})?)"
    amounts = re.findall(pattern, email)
    total = Decimal("0")
    for amount in amounts:
        total += Decimal(amount.replace(",", "."))
    return total

if __name__ == "__main__":
    with open(BASE_DIR / "report.txt", "r", encoding="utf-8") as file:
        email = file.read()
    print(f"Total purchases: €{shopping_total(email):.2f}")
```

### zad_3_5.py

3.5. Many applications require that you create an account with a username and password to use them. Often, applications specify requirements for the username and password. Write a program that checks whether a username and password entered from the keyboard meet the requirements below. Use regular expressions.

```python
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

import re


def valid_credentials(username, password):
    username_match = re.fullmatch(r"[a-z]{6,}", username)
    password_match = re.fullmatch(r"[A-Za-z0-9_]{8,}", password)
    return username_match is not None and password_match is not None

if __name__ == "__main__":
    username = input("Username: ")
    password = input("Password: ")
    if valid_credentials(username, password):
        print("Username and password meet the requirements")
    else:
        print("Incorrect username or password format")
```

### read_file.py

4.3. Odczyt nieistniejącego pliku

```python
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

###
# Reads a non-existent file
#

# there is no file with this name on the disk
file_name = BASE_DIR / 'xyz.txt'

with open(file_name) as file:
    content = file.read()
```

### read_file_try_except.py

4.3. Odczyt nieistniejącego pliku

```python
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

###
# Reads a non-existent file
# with try-except block
#

# there is no file with this name on the disk
file_name = BASE_DIR / 'xyz.txt'

try:
    with open(file_name) as file:
        content = file.read()
except FileNotFoundError:
    print(f"Hey! The file {file_name} does not exist.")
```

### zad_4_4.py

4.4. Write a program that displays the first five lines from the it_company.csv file and then prints 'Press Enter key...' in the next line and waits for the Enter key to be pressed. The program repeats printing the next five lines from the file, waiting for the Enter key to be pressed each time.

```python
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
```

### emails.py

4.5. Funkcje odczytujące wiadomość za pomocą regex

```python
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

import re


def _read_email():
    with open(BASE_DIR / "email.txt", "r", encoding="utf-8") as file:
        return file.read()


def _header(name, text):
    headers = re.split(r"\r?\n\r?\n", text, maxsplit=1)[0]
    headers = re.sub(r"\r?\n[ \t]+", " ", headers)
    match = re.search(rf"^{name}:[ \t]*(.*)$", headers, re.MULTILINE | re.IGNORECASE)
    return match.group(1).strip() if match else ""


def _address(header):
    match = re.search(r"[A-Za-z0-9.!#$%&'*+/=?^_`{|}~-]+@[A-Za-z0-9.-]+", header)
    return match.group(0) if match else ""


def email_sender():
    return _address(_header("From", _read_email()))


def email_recipient():
    return _address(_header("To", _read_email()))


def email_subject():
    return _header("Subject", _read_email())


def email_body():
    parts = re.split(r"\r?\n\r?\n", _read_email(), maxsplit=1)
    return parts[1] if len(parts) == 2 else ""
```

### zad_4_5.py

4.5. The file email.txt contains a raw email. Write a program that uses regular expressions to fetch and print:

```python
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

import emails

if __name__ == "__main__":
    print("Sender:", emails.email_sender())
    print("Recipient:", emails.email_recipient())
    print("Subject:", emails.email_subject())
    print("Body:")
    print(emails.email_body())
```

### zad_4_6.py

4.6. Write a program that calculates the number of lines, characters and words for any text file. The user enters the name of the file from the keyboard. Use a try-except block to avoid interrupting your program when the user enters a filename that doesn't exist. Print the result of the calculation. To check if the program is working correctly, find 3 text files on the Internet and use them to test the program.Sample result:

```python
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

def file_statistics(file_name):
    line_count = 0
    character_count = 0
    word_count = 0
    with open(file_name, "r", encoding="utf-8") as file:
        for line in file:
            line_count += 1
            character_count += len(line)
            word_count += len(line.split())
    return line_count, character_count, word_count

if __name__ == "__main__":
    file_name = input("File name: ")
    path = Path(file_name)
    if not path.is_absolute():
        path = BASE_DIR / path
    try:
        lines, characters, words = file_statistics(path)
    except FileNotFoundError:
        print("File does not exist")
    except UnicodeDecodeError:
        print("The file is not valid UTF-8 text")
    except OSError as error:
        print(f"Cannot read file: {error}")
    else:
        print("Number of lines:", lines)
        print("Number of characters:", characters)
        print("Number of words:", words)
```

### zad_4_7.py

4.7. Write a program that calculates the number of vowels in the text entered from the keyboard. Use regular expressions.

```python
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

import re


def count_vowels(text):
    return len(re.findall(r"[aeiouyąęó]", text, flags=re.IGNORECASE))

if __name__ == "__main__":
    text = input("Enter text: ")
    print("Number of vowels:", count_vowels(text))
```

### zad_4_8.py

4.8. The files.txt contains a list of file names. Write a program that prints only those file names whose extensions consist of exactly four characters (e.g. .html).

```python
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
```

### zad_4_9.py

4.9. Convenient processing of CSV documents is possible using the CSV module. Find on the Internet how to use this module. Then write a program that, based on the it_company.csv file, prints the first name, last name and email (in the given order, without Job Title) of people employed in the position of 'Graphic Designer'. Sample result:

```python
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

import csv

if __name__ == "__main__":
    print("GRAPHIC DESIGNERS")
    print("=================")
    with open(BASE_DIR / "it_company.csv", "r", encoding="utf-8", newline="") as file:
        for employee in csv.DictReader(file):
            if employee["Job Title"] == "Graphic Designer":
                print(f'{employee["First Name"]} {employee["Last Name"]},{employee["Email"]}')
```

### zad_4_10.py

4.10. The clothing.csv contains a list of clothing in stock. Write a program that prints those products whose price is less than 60 and whose stock is less than 40.

```python
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

import csv
from decimal import Decimal

if __name__ == "__main__":
    with open(BASE_DIR / "clothing.csv", "r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
        print(",".join(reader.fieldnames))
        for product in reader:
            if Decimal(product["Price"]) < 60 and int(product["Stock_Quantity"]) < 40:
                print(",".join(product.values()))
```

### zad_4_11.py

4.11.  Write a program that calculates, prints, and saves to a text file integers from 1 to 100 and their second and third powers. Sample result:

```python
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent



if __name__ == "__main__":
    with open(BASE_DIR / "powers.txt", "w", encoding="utf-8") as file:
        for number in range(1, 101):
            line = f"{number},{number ** 2},{number ** 3}"
            print(line)
            file.write(line + "\n")
```

### zad_4_12.py

4.12. The file books.csv contains a list of books. Write a program that copies the book data from a given genre to its corresponding file. Use functions to divide the program into logical parts.

```python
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
```

### zad_3_2.py

3.2. Wzorce rozwiązań RegexOne

```python
import re

PATTERNS = {'lesson/introduction_abcs': 'abc', 'lesson/letters_and_digits': '\\d+', 'lesson/wildcards_dot': '...\\.', 'lesson/matching_characters': '[cmf]an', 'lesson/excluding_characters': '[^b]og', 'lesson/character_ranges': '[A-C][n-p][a-c]', 'lesson/repeating_characters': 'waz{3,5}up', 'lesson/kleene_operators': 'aa+b*c+', 'lesson/optional_characters': '\\d+ files? found\\?', 'lesson/whitespaces': '\\d\\.\\s+abc', 'lesson/line_beginning_end': '^Mission: successful$', 'lesson/capturing_groups': '^(file.+)\\.pdf$', 'lesson/nested_groups': '(\\w+ (\\d{4}))', 'lesson/more_groups': '(\\d+)x(\\d+)', 'lesson/conditionals': 'I love (?:cats|dogs)', 'lesson/misc_meta_characters': '.+', 'problem/matching_decimal_numbers': '^-?\\d+(?:,\\d{3})*(?:\\.\\d+)?(?:e[+-]?\\d+)?$', 'problem/matching_phone_numbers': '^(?:1[ -]?)?\\(?(\\d{3})\\)?[ -]?\\d{3}[ -]?\\d{4}$', 'problem/matching_emails': '^([\\w.]+)', 'problem/matching_html': '^<([A-Za-z][A-Za-z0-9]*)\\b', 'problem/matching_filenames': '^(\\w+)\\.(jpg|png|gif)$', 'problem/trimming_whitespace': '^\\s*(.*?)\\s*$', 'problem/extracting_log_data': '(\\w+)\\(([\\w.]+):(\\d+)\\)', 'problem/extracting_url_data': '^(\\w+)://([\\w.-]+)(?::(\\d+))?'}

if __name__ == "__main__":
    for lesson, pattern in PATTERNS.items():
        print(f"{lesson}: {pattern}")
```


# 3.2. Rozwiązania ćwiczeń RegexOne

Wzorce można wkleić w odpowiednie pola na stronie kursu. Sprawdzono dopasowania i grupy przechwytujące dla wszystkich przykładów z 24 ćwiczeń (16 lekcji, wliczając 1½, oraz 8 problemów dodatkowych). Strony końcowe kursu są stronami informacyjnymi. Wzorce są także zgodne z modułem re w Pythonie.

| Ćwiczenie | Wzorzec |
|---|---|
| [Lekcja — introduction_abcs](https://regexone.com/lesson/introduction_abcs) | `abc` |
| [Lekcja — letters_and_digits](https://regexone.com/lesson/letters_and_digits) | `\d+` |
| [Lekcja — wildcards_dot](https://regexone.com/lesson/wildcards_dot) | `...\.` |
| [Lekcja — matching_characters](https://regexone.com/lesson/matching_characters) | `[cmf]an` |
| [Lekcja — excluding_characters](https://regexone.com/lesson/excluding_characters) | `[^b]og` |
| [Lekcja — character_ranges](https://regexone.com/lesson/character_ranges) | `[A-C][n-p][a-c]` |
| [Lekcja — repeating_characters](https://regexone.com/lesson/repeating_characters) | `waz{3,5}up` |
| [Lekcja — kleene_operators](https://regexone.com/lesson/kleene_operators) | `aa+b*c+` |
| [Lekcja — optional_characters](https://regexone.com/lesson/optional_characters) | `\d+ files? found\?` |
| [Lekcja — whitespaces](https://regexone.com/lesson/whitespaces) | `\d\.\s+abc` |
| [Lekcja — line_beginning_end](https://regexone.com/lesson/line_beginning_end) | `^Mission: successful$` |
| [Lekcja — capturing_groups](https://regexone.com/lesson/capturing_groups) | `^(file.+)\.pdf$` |
| [Lekcja — nested_groups](https://regexone.com/lesson/nested_groups) | `(\w+ (\d{4}))` |
| [Lekcja — more_groups](https://regexone.com/lesson/more_groups) | `(\d+)x(\d+)` |
| [Lekcja — conditionals](https://regexone.com/lesson/conditionals) | `I love (?:cats\|dogs)` |
| [Lekcja — misc_meta_characters](https://regexone.com/lesson/misc_meta_characters) | `.+` |
| [Problem — matching_decimal_numbers](https://regexone.com/problem/matching_decimal_numbers) | `^-?\d+(?:,\d{3})*(?:\.\d+)?(?:e[+-]?\d+)?$` |
| [Problem — matching_phone_numbers](https://regexone.com/problem/matching_phone_numbers) | `^(?:1[ -]?)?\(?(\d{3})\)?[ -]?\d{3}[ -]?\d{4}$` |
| [Problem — matching_emails](https://regexone.com/problem/matching_emails) | `^([\w.]+)` |
| [Problem — matching_html](https://regexone.com/problem/matching_html) | `^<([A-Za-z][A-Za-z0-9]*)\b` |
| [Problem — matching_filenames](https://regexone.com/problem/matching_filenames) | `^(\w+)\.(jpg\|png\|gif)$` |
| [Problem — trimming_whitespace](https://regexone.com/problem/trimming_whitespace) | `^\s*(.*?)\s*$` |
| [Problem — extracting_log_data](https://regexone.com/problem/extracting_log_data) | `(\w+)\(([\w.]+):(\d+)\)` |
| [Problem — extracting_url_data](https://regexone.com/problem/extracting_url_data) | `^(\w+)://([\w.-]+)(?::(\d+))?` |

W problemie dotyczącym białych znaków użyto niechciwego `.*?`, aby końcowe spacje nie wchodziły do grupy. W problemie URL nawias grupujący port jest nieprzechwytujący. Wynikiem są trzy grupy: protokół, host i opcjonalny port.

Wzorce rozwiązują konkretne ćwiczenia kursu. Skrypt zad_3_3.py zawiera dodatkowo wzorce do tekstu Alice/John/Mike z załączonego zadania.
