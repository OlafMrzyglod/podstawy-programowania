# DICTIONARIES, STACKS AND QUEUES — rozwiązania

Rozpakuj cały ZIP do jednego folderu i otwórz go w VS Code. Przykład uruchomienia na Windows: `py zad_3_3.py`. Na macOS lub Linux użyj `python3 zad_3_3.py`. Wymagana jest tylko standardowa biblioteka Pythona.

Dane JSON, CSV i TXT są dołączone. Programy szukają plików obok skryptu. Pliki wynikowe również zapisują w tym folderze. Wszystkie kody są w Rozwiazania.md.

## Powiązanie plików z zadaniami

- 1.1 — słownik przechowuje pary unikalny klucz–wartość. 1.2 — podstawowe operacje przedstawia zad_1_2.py.
- 1.3–1.8 — zad_1_3.py do zad_1_8.py.
- 2.1 — zbiór usuwa duplikaty. `&` daje część wspólną, `|` sumę, `-` różnicę, `^` różnicę symetryczną, a issubset sprawdza zawieranie.
- 2.2–2.6 — zad_2_2.py do zad_2_6.py. Kolejność wypisywania zbiorów może się zmieniać.
- 3.1 — oryginalny stack_example.py oraz zmieniony zad_3_1.py z liczbami. Stos działa według LIFO: ostatni dodany element jest pobierany pierwszy.
- 3.2 — back.py, uzupełniony na podstawie pliku z paczki.
- 3.3–3.4 — sprawdzanie nawiasów i zamiana liczby na zapis binarny z użyciem stosu.
- 4.1 — queue_example.py z paczki. Kolejka działa według FIFO: pierwszy dodany element jest pobierany pierwszy.
- 4.2 — kolejka plików w zad_4_2.py. Wypisuje komunikat symulujący drukowanie.
- 5.3–5.9, 5.11–5.14 i 5.16–5.23 — osobne pliki o numerach zadań.
- 5.1, 5.2 i 5.10 odsyłają do podręcznika lub filmów. 5.15 wyjaśnia JSON. W JSON używa się podwójnych cudzysłowów, wartości true/false/null oraz słowników i list. json.load odczytuje JSON, a json.dump zapisuje go do pliku.
- 5.23 — zad_5_23.py wyświetla euro.json. download_euro.py umożliwia ponowne pobranie danych z API NBP. Plik euro.json zawiera 10 rzeczywistych notowań tabeli C od 2026-11-16 do 2026-11-27.

## Ważne szczegóły rozwiązań

- 1.3: opis telefonu jest przykładowy. 1.5: populacje są umownymi danymi ćwiczeniowymi. 5.21: jako przykładowy ulubiony film wybrano Inception.
- 1.4: name i surname mają typ str, age ma typ int, hobby ma typ list, married ma typ bool, a phone ma typ dict. Program wypisuje także te typy.
- 1.7: liczony jest stan magazynowy w sztukach, czyli suma ilości wszystkich produktów.
- 1.8: każda cena jest osobno zaokrąglana do 2 miejsc po przecinku przed obliczeniem nowej sumy.
- 3.1: dwa ostatnio dodane elementy to 8 i 9. Są zdejmowane ze stosu. Następnie pętla while sumuje pozostałe wartości.
- 3.2: bieżąca strona jest przechowywana osobno od historii. Początkowo jest nią microsoft.com. Wpisanie nowego adresu odkłada poprzedni na stos. 0 wraca do poprzedniej strony. 0 przy pustej historii kończy program, zgodnie ze szkieletem zadania. Puste wejście jest pomijane.
- 3.3: inne znaki niż nawiasy są ignorowane. Brak nawiasów daje True.
- 3.4: obsłużono też zero, dla którego wynikiem jest "0".
- 5.5: split dzieli tekst według białych znaków. Zliczanie rozróżnia wielkość liter i zachowuje interpunkcję w słowach, zgodnie z prostym algorytmem zadania.
- 5.7: avg_price używa round, czyli zaokrągla połówki do najbliższej liczby parzystej. Średnia dla Krakowa 402.5 daje 402, a dla Sopotu 413.75 daje 414. Miasta porównywane są według średnich przed zaokrągleniem.
- 5.9: użyto mapowania liter z dołączonego province.csv i wszystkich 100 wierszy vehicle.txt.
- 5.11: voting.json zaczyna od pustego słownika. Każde uruchomienie dodaje jeden głos. Nieistniejący plik zostaje utworzony. Błędny JSON wywołuje komunikat zamiast nadpisania danych. Zapis używa pliku tymczasowego i podmiany gotowego pliku. Ćwiczenie jest przeznaczone do kolejnych uruchomień pojedynczego programu.
- 5.13: wpisuj jeden token na raz. Znaki – i − są rozpoznawane jako minus, co uwzględnia zapis w ostatnim przykładzie. Błąd, np. brak operandów lub dzielenie przez zero, pozostawia stos bez utraty argumentów i pozwala kontynuować wprowadzanie.
- 5.14: numerki zaczynają się od 1 i rosną w ramach bieżącego uruchomienia.
- 5.19: liczba pokoi oznacza liczbę różnych room_number w rezerwacjach. Wartość rezerwacji to nights * price_per_night.
- 5.20: patient.json zawiera dokładnie fikcyjne dane przykładowe z polecenia.
- 5.22: produkt ma pola name (str), price (float), paid (bool). Cena jest zaokrąglana do dwóch miejsc. JSON może zapisać 12.50 jako 12.5 — wartość i typ pozostają takie same. Dołączony produkt Keyboard/123.45/false jest przykładem działania.
- 5.23: tabela C zawiera bid (kupno) i ask (sprzedaż). Ostatnie 10 notowań obejmuje dni publikacji, a nie 10 kolejnych dni kalendarzowych. Uruchom download_euro.py, aby zaktualizować plik na późniejszy dzień.

## RPN — objaśnienie i wyniki zadania 5.13

W odwrotnej notacji polskiej operator jest zapisywany po argumentach. Liczby trafiają na stos. Operator pobiera ostatnie dwa argumenty i odkłada wynik. Pierwsza zdjęta liczba jest prawym argumentem, a druga lewym. Dlatego `7 2 -` oznacza 7 - 2.

| Wyrażenie RPN | Wynik |
|---|---:|
| `2 3 + =` | 5 |
| `2 4 1 + * =` | 10 |
| `2 3 + 4 5 + * =` | 45 |
| `8 3 1 + / 3 2 - 4 + * =` | 10 |

Do uruchomienia interaktywnego wpisuj tokeny w osobnych wierszach. Do użycia w innym programie można zaimportować evaluate_rpn i przekazać całe wyrażenie jako napis.

## Przykładowe wyniki

- 1.6: David, Diana, Daniel, Dominic wraz z numerami.
- 1.7: 330 sztuk towaru.
- 1.8: przed obniżką 235.95, po obniżce 212.35.
- 2.3: nieobecni John i Sara.
- 2.6: False, ponieważ brakuje execute.
- 3.1: suma dwóch ostatnich 17 i suma pozostałych 17.
- 3.3: True, False, False.
- 3.4: 18 → 10010.
- 5.4: 105 godzin.
- 5.5: cat 3, dog 1, mouse 2, rat 1.
- 5.7: Krakow 402, Sopot 414; taniej w Krakowie.
- 5.8: 8.54.
- 5.9: 100 pojazdów, w tym 11 z Małopolskiego.
- 5.18: Bella, Max, Lucy, Rocky, Daisy.
- 5.19: 5 pokoi; 3 opłacone rezerwacje na 1350.00; 2 nieopłacone na 900.00.

## Weryfikacja

Sprawdzono składnię 39 plików Python, uruchomiono 38 lokalnych programów/przykładów i sprawdzono pobieranie na zapisanej odpowiedzi NBP. Dane NBP pobrano także rzeczywistym żądaniem HTTPS. Sprawdzono LIFO, FIFO, historię stron, nawiasy, zapis binarny zera, odwracanie tekstu z polskimi znakami, kolejność argumentów i błędy RPN, kolejne głosy, podsumowania rezerwacji i typy danych produktu. Wszystkie dołączone pliki JSON są poprawne.

## Źródła zadań internetowych

- [NBP — dokumentacja API](https://api.nbp.pl/en.html).
- [NBP — ostatnie 10 kursów EUR, tabela C](https://api.nbp.pl/api/exchangerates/rates/c/eur/last/10/?format=json).
- [RPN — wyjaśnienie MathWorld](https://mathworld.wolfram.com/ReversePolishNotation.html).
- [Stos i RPN — materiały dydaktyczne Uniwersytetu Cambridge](https://www-jmg.ch.cam.ac.uk/cil/SGTL/rpn.html).
- [Dokumentacja split](https://docs.python.org/3/library/stdtypes.html#str.split).

## Pliki programów

- `zad_1_2.py` — 1.2 — Familiarize yourself with the basic operations you can perform on a dictionary.
- `zad_1_3.py` — 1.3 — Create a dictionary describing your mobile phone. Use 6 key-value pairs of data. Then, using `for` loop, display the contents of the dictionary. To read a key and value, use the `items()` method. Sample result:
- `zad_1_4.py` — 1.4 — Create a dictionary as in the example below. Do you know what type of value was used in each of the six key-value pairs?
- `zad_1_5.py` — 1.5 — Create an array with 5 dictionaries, each containing a country and its population. Then, print the array contents. Sample result:
- `zad_1_6.py` — 1.6 — Write a program that prints details of people from the phone book whose names start with the letter 'D'.
- `zad_1_7.py` — 1.7 — The following data contains information about the number of products available in a computer store. Write a program that prints:
- `zad_1_8.py` — 1.8 — The data below contains a price list of items from a clothing store along with their prices. Due to a seasonal sale, the store is reducing the price of each item by 10%. Write a program that:
- `zad_2_2.py` — 2.2 — The following program removes duplicate email addresses. Complete and run the program.
- `zad_2_3.py` — 2.3 — The following program identifies students who are absent. Complete and run the program.
- `zad_2_4.py` — 2.4 — The program below finds spam in received emails. Complete the program that displays those received email addresses that are on the spam list.
- `zad_2_5.py` — 2.5 — Two contact lists retrieved from a database contain email addresses. Write a program that combines these lists and simultaneously removes duplicates.
- `zad_2_6.py` — 2.6 — In an operating system, each user has some permissions. The user wants to perform some action that requires specific permissions. Write a program that checks whether the user has the required persmission.
- `stack_example.py` — 3.1 — oryginalny przykład
- `queue_example.py` — 4.1 — oryginalny przykład
- `zad_3_1.py` — 3.1 — A stack is a linear data structure that follows the Last In, First Out (LIFO) principle. This means the last element added to the stack is the first one to be removed. Think of a stack as a pile of plates — the last plate you place on the top is the first one you'll take off.
- `back.py` — 3.2 — uzupełniony program historii stron
- `zad_3_3.py` — 3.3 — Define a function that returns true if the brackets `()`, `{}`, `[]` are used correctly in the given expression. Otherwise, the function returns false. Then write a program that checks the correctness of the expressions given below.
- `zad_3_4.py` — 3.4 — Write a program that converts any natural number to a binary number. Use the stack. To convert a number, divide the number by 2, each time taking the remainder of the division and putting the remainder on the stack. Repeat the division until the number you are dividing is zero. Then pop and display all values from the stack. Sample result for number 18:
- `zad_4_2.py` — 4.2 — Using a queue, write a program that manages a queue of files to print.
- `zad_5_3.py` — 5.3 — Write a program to translate words from English to Polish. The user enters a word in English from the keyboard. The program displays the translation of the word or information that the translation is unavailable.
- `zad_5_4.py` — 5.4 — A dictionary contains course names along with the number of hours. Write a program that calculates and prints the total number of hours. Sample results:
- `zad_5_5.py` — 5.5 — Write a program that counts how many times each word appears in a paragraph. 
- `zad_5_6.py` — 5.6 — The program contains two dictionaries with personal data:
- `zad_5_7.py` — 5.7 — A program contains two functions:
- `zad_5_8.py` — 5.8 — Write a program to calculate the total cost of a shopping cart using a price list.
- `zad_5_9.py` — 5.9 — A traffic camera records passing vehicles. The camera saves their registration numbers in the file `vehicle.txt`. Write a program that calculates and prints how many registered cars come from each province of Poland. The list of provinces and the corresponding first letters of the vehicle registration numbers are contained in the file `province.csv`.
- `zad_5_11.py` — 5.11 — Write a program to record voting. Voting results are saved in the voting.json file with the structure below. The program takes a person's name from the keyboard and increases the number of votes for that person by 1. If this is a new person, they are added to the list with a vote count of 1. You can run the program multiple times to add additional votes to the json file.
- `zad_5_12.py` — 5.12 — Define a function that takes a string as input and uses a stack to reverse it. Then, write a program to reverse any text entered from the keyboard.
- `zad_5_13.py` — 5.13 — Search the Internet and familiarise yourself with RPN (Reverse Polish Notation). Then, write a program that calculates RPN expressions. RPN can be conveniently evaluated using a stack structure. A user can enter from the keyboard any number, an operator (+ - \* / ) or the equal sign (=).
- `zad_5_14.py` — 5.14 — Write a program that supports customer service in an office. Use the queue. Each new customer receives a ticket with an automatically assigned consecutive number and is added to the end of the queue. The next customer to be served is taken from the beginning of the queue.
- `zad_5_16.py` — 5.16 — The computer.json file contains sample computer data. Open the json file in an editor and review its contents. Notice that the file contains a single dictionary of data.
- `zad_5_17.py` — 5.17 — The cities.json file contains data about selected cities in Poland. Open the json file in an editor and review its contents. Notice that the file contains an array of dictionaries.
- `zad_5_18.py` — 5.18 — The file dogs.json contains data about dogs. Write a program that prints information about dogs younger than 5 years.
- `zad_5_19.py` — 5.19 — The hotel's IT system contains a list of reserved rooms. The data is contained in the reservations.json file. Write a program that prints the summary information as stated below. Break your program into smaller parts defining functions.
- `zad_5_20.py` — 5.20 — The following program writes data to a json file. Analyze this program. Then, run the program and see if the json file is created. Display the created json file in the editor.
- `zad_5_21.py` — 5.21 — Create a dictionary that describes your favorite book or movie with at least five key-value pairs. Then, create a program that writes the dictionary data to the favourite.json file.
- `zad_5_22.py` — 5.22 — Write a program that takes data from the keyboard about a purchased product:
- `zad_5_23.py` — 5.23 — The website <https://api.nbp.pl/en.html> contains data on exchange rates published by the National Bank of Poland. The service provides data both in json and xml formats. Display the last ten Euro exchange rates in json format in a web browser. Then, save the data to the `euro.json` file. Finally, write a program that displays the data from the `euro.json` file in the following format:
- `download_euro.py` — 5.23 — ponowne pobranie 10 najnowszych notowań

## Kody rozwiązań

### zad_1_2.py

1.2 — Familiarize yourself with the basic operations you can perform on a dictionary.

```python
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent



if __name__ == "__main__":
    student = {"name": "John", "age": 22, "major": "Computer Science"}
    print(student["name"])
    student["grade"] = "A"
    student["age"] = 23
    del student["major"]
    print(student)
    fruits = {"apple": 3, "banana": 5, "orange": 2}
    for key in fruits:
        print(key)
    for value in fruits.values():
        print(value)
    for key, value in fruits.items():
        print(f"The count of {key} is {value}")
    person = {"name": "Alice", "age": 30}
    print("Name is present in the dictionary." if "name" in person else "Name is not present.")
```

### zad_1_3.py

1.3 — Create a dictionary describing your mobile phone. Use 6 key-value pairs of data. Then, using `for` loop, display the contents of the dictionary. To read a key and value, use the `items()` method. Sample result:

```python
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent



if __name__ == "__main__":
    mobile = {"brand": "Example", "model": "Phone X", "OS": "Android",
              "storage_GB": 128, "screen_inches": 6.1, "has_5G": True}
    for key, value in mobile.items():
        print(f"{key} : {value}")
```

### zad_1_4.py

1.4 — Create a dictionary as in the example below. Do you know what type of value was used in each of the six key-value pairs?

```python
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent



if __name__ == "__main__":
    person = {'name': 'Marek', 'surname': 'Banach', 'age': 25, 'hobby': ['swimming', 'excursions'], 'married': True, 'phone': {'landline': '123444321', 'mobile': '777888999'}}
    for key, value in person.items():
        print(f"{key}: {type(value).__name__}")
    print("Name:", person["name"])
    print("Hobby:", person["hobby"])
    print("Original:", person)
    person["surname"] = "Nowak"
    person["married"] = not person["married"]
    person["gender"] = "male"
    person["hobby"].append("bicycle")
    person["phone"]["work"] = "313131444"
    for key, value in person.items():
        print(f"{key}: {value}")
```

### zad_1_5.py

1.5 — Create an array with 5 dictionaries, each containing a country and its population. Then, print the array contents. Sample result:

```python
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent



if __name__ == "__main__":
    # Example population data for the exercise.
    countries = [{"name": "Poland", "population": 38000000},
                 {"name": "Germany", "population": 83000000},
                 {"name": "France", "population": 68000000},
                 {"name": "Japan", "population": 125000000},
                 {"name": "Canada", "population": 38000000}]
    print(f"{'COUNTRY':10} POPULATION")
    for country in countries:
        print(f"{country['name']:10} {country['population']}")
```

### zad_1_6.py

1.6 — Write a program that prints details of people from the phone book whose names start with the letter 'D'.

```python
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent



if __name__ == "__main__":
    phone_book = {'John': '555-1234', 'David': '555-5678', 'Bob': '555-8765', 'Charlie': '555-4321', 'Diana': '555-9876', 'Eve': '555-6543', 'Frank': '555-3456', 'Grace': '555-7890', 'Hank': '555-1111', 'Ivy': '555-2222', 'Jack': '555-3333', 'Daniel': '555-4444', 'Liam': '555-5555', 'Mia': '555-6666', 'Nina': '555-7777', 'Oscar': '555-8888', 'Paul': '555-9999', 'Dominic': '555-1010', 'Rachel': '555-2020', 'Sam': '555-3030'}
    for name, phone in phone_book.items():
        if name.startswith("D"):
            print(name, phone)
```

### zad_1_7.py

1.7 — The following data contains information about the number of products available in a computer store. Write a program that prints:

```python
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent



if __name__ == "__main__":
    products = {'Laptop': 15, 'Desktop PC': 10, 'Monitor': 25, 'Keyboard': 50, 'Mouse': 60, 'External Hard Drive': 30, 'Printer': 12, 'Router': 20, 'USB Flash Drive': 100, 'Graphics Card': 8}
    total = 0
    for name, quantity in products.items():
        print(f"{name}: {quantity}")
        total += quantity
    print("Total number of products:", total)
```

### zad_1_8.py

1.8 — The data below contains a price list of items from a clothing store along with their prices. Due to a seasonal sale, the store is reducing the price of each item by 10%. Write a program that:

```python
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

def print_prices(prices):
    for name, price in prices.items():
        print(f"{name}: {price:.2f}")
    print(f"Total value: {sum(prices.values()):.2f}")

if __name__ == "__main__":
    price_list = {'T-shirt': 19.99, 'Jeans': 49.99, 'Jacket': 89.99, 'Sneakers': 59.99, 'Hat': 15.99}
    print("Before discount:")
    print_prices(price_list)
    for name in price_list:
        price_list[name] = round(price_list[name] * 0.90, 2)
    print("After 10% discount:")
    print_prices(price_list)
```

### zad_2_2.py

2.2 — The following program removes duplicate email addresses. Complete and run the program.

```python
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent



if __name__ == "__main__":
    emails = ["john@example.com", "jane@example.com", "john@example.com", "alex@example.com"]
    unique_emails = set(emails)
    print(unique_emails)
```

### zad_2_3.py

2.3 — The following program identifies students who are absent. Complete and run the program.

```python
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent



if __name__ == "__main__":
    all_students = {"Alice", "John", "Sara", "Bob"}
    attended_students = {"Alice", "Bob"}
    absent_students = all_students - attended_students
    print(absent_students)
```

### zad_2_4.py

2.4 — The program below finds spam in received emails. Complete the program that displays those received email addresses that are on the spam list.

```python
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent



if __name__ == "__main__":
    emails_received = {"john@example.com", "spam1@example.com", "spam2@example.com", "jane@example.com"}
    spam_list = {"spam1@example.com", "spam2@example.com"}
    spam_emails = emails_received & spam_list
    print("Spam emails:", spam_emails)
```

### zad_2_5.py

2.5 — Two contact lists retrieved from a database contain email addresses. Write a program that combines these lists and simultaneously removes duplicates.

```python
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent



if __name__ == "__main__":
    contacts_A = {"john@example.com", "alice@example.com", "bob@example.com"}
    contacts_B = {"bob@example.com", "michael@example.com", "sara@example.com"}
    merged_contacts = contacts_A | contacts_B
    print("Merged contacts:", merged_contacts)
```

### zad_2_6.py

2.6 — In an operating system, each user has some permissions. The user wants to perform some action that requires specific permissions. Write a program that checks whether the user has the required persmission.

```python
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent



if __name__ == "__main__":
    required_permissions = {"read", "write", "execute"}
    user_permissions = {"read", "write"}
    has_permissions = required_permissions.issubset(user_permissions)
    print(has_permissions)
```

### stack_example.py

3.1 — oryginalny przykład

```python
import queue

"""
A stack is a linear data structure that follows
the Last In, First Out (LIFO) principle.
This means the last element added to the stack
is the first one to be removed. Think of a stack
as a pile of plates — the last plate you place
on the top is the first one you'll take off.
"""

# creates a stack
cards = queue.LifoQueue()

# adds elements to the top of the stack
cards.put('King of Hearts \u2665')    
cards.put('Queen of Diamonds \u2666')  
cards.put('Jack of Spades \u2660')     

## prints number of elements of the stack
print('Number of stack elements:', cards.qsize())

# removes and prints elements from the top of the stack
while not cards.empty():
    card = cards.get()
    print(card)

"""
Note the order of the printed elements.
The last added element is printed first.
"""
```

### queue_example.py

4.1 — oryginalny przykład

```python
import queue

"""
A queue is a linear data structure that follows
the First In, First Out (FIFO) principle.
This means that the first element added to the queue
will be the first one to be removed. A queue operates
similarly to a real-life queue, such as a line of people
waiting for a service — the person who arrives first
is served first.
"""

# creates a queue
people = queue.Queue()

# adds items to the end of the queue
people.put('Michael')    
people.put('Charlotte')  
people.put('Olivia')     

## prints number of elements of the queue
print('Number of queue elements:', people.qsize())

# gets and prints items from the queue
while not people.empty():
    person = people.get()
    print(person)
```

### zad_3_1.py

3.1 — A stack is a linear data structure that follows the Last In, First Out (LIFO) principle. This means the last element added to the stack is the first one to be removed. Think of a stack as a pile of plates — the last plate you place on the top is the first one you'll take off.

```python
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

import queue

if __name__ == "__main__":
    numbers = queue.LifoQueue()
    for number in (2, 3, 7, 4, 1, 9, 8):
        numbers.put(number)
    last_two_sum = numbers.get() + numbers.get()
    print("Sum of the last two numbers:", last_two_sum)
    total = 0
    while not numbers.empty():
        total += numbers.get()
    print("Sum of remaining numbers:", total)
```

### back.py

3.2 — uzupełniony program historii stron

```python
import queue

# create a visited_websites
visited_websites = queue.LifoQueue()

# some previously visited websites
visited_websites.put('instagram.com')
visited_websites.put('uek.krakow.pl')
visited_websites.put('microsoft.com')

# The stack stores previous pages; current page is separate.
current_website = visited_websites.get()

while True:
   website = input('Enter website name (0 for back): ')

   if website == '0':
      if visited_websites.empty():
         break
      else:
         print('<-- Going back to a previously visited website')
         website = visited_websites.get()
   elif website != "":
      visited_websites.put(current_website)
   else:
      continue

   current_website = website

   # print name of website you are currently viewing
   print('You are currently viewing:', website)
   print()
```

### zad_3_3.py

3.3 — Define a function that returns true if the brackets `()`, `{}`, `[]` are used correctly in the given expression. Otherwise, the function returns false. Then write a program that checks the correctness of the expressions given below.

```python
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

import queue


def brackets_ok(expression):
    stack = queue.LifoQueue()
    matching = { ")": "(", "]": "[", "}": "{" }
    for char in expression:
        if char in "([{":
            stack.put(char)
        elif char in matching:
            if stack.empty() or stack.get() != matching[char]:
                return False
    return stack.empty()

if __name__ == "__main__":
    expressions = ["[(2+3)*4+5]/6-{(7*8)+[4]}", "[(2+3]/4)", "(2-3*4+(5/6)"]
    for expression in expressions:
        print(expression, "->", brackets_ok(expression))
```

### zad_3_4.py

3.4 — Write a program that converts any natural number to a binary number. Use the stack. To convert a number, divide the number by 2, each time taking the remainder of the division and putting the remainder on the stack. Repeat the division until the number you are dividing is zero. Then pop and display all values from the stack. Sample result for number 18:

```python
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

import queue


def to_binary(number):
    if number < 0:
        raise ValueError("Enter a nonnegative integer")
    stack = queue.LifoQueue()
    if number == 0:
        stack.put(0)
    while number > 0:
        stack.put(number % 2)
        number //= 2
    result = ""
    while not stack.empty():
        result += str(stack.get())
    return result

if __name__ == "__main__":
    number = int(input("Natural number: "))
    print("Binary number:", to_binary(number))
```

### zad_4_2.py

4.2 — Using a queue, write a program that manages a queue of files to print.

```python
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

import queue

if __name__ == "__main__":
    files_to_print = queue.Queue()
    while True:
        print("1. Add file to print\n2. Print file\n0. Quit")
        menu = input("Select an option: ")
        if menu == "1":
            file_name = input("Enter file name to print: ").strip()
            if file_name:
                files_to_print.put(file_name)
        elif menu == "2":
            if not files_to_print.empty():
                file_name = files_to_print.get()
                print(f"File {file_name} is currently being printed. Please wait!")
            else:
                print("Print queue is empty")
        elif menu == "0":
            break
        else:
            print("Invalid option")
```

### zad_5_3.py

5.3 — Write a program to translate words from English to Polish. The user enters a word in English from the keyboard. The program displays the translation of the word or information that the translation is unavailable.

```python
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent



if __name__ == "__main__":
    translations = {'computer': 'komputer', 'mouse': 'myszka', 'keyboard': 'klawiatura', 'printer': 'drukarka'}
    word = input("English word: ").strip().lower()
    print(translations.get(word, "Translation unavailable"))
```

### zad_5_4.py

5.4 — A dictionary contains course names along with the number of hours. Write a program that calculates and prints the total number of hours. Sample results:

```python
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent



if __name__ == "__main__":
    winter_semester = {'math': 60, 'programming': 30, 'history': 15}
    print(f"The total number of hours in the winter semester is {sum(winter_semester.values())}")
```

### zad_5_5.py

5.5 — Write a program that counts how many times each word appears in a paragraph. 

```python
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

def word_counts(paragraph):
    counts = {}
    for word in paragraph.split():
        counts[word] = counts.get(word, 0) + 1
    return counts

if __name__ == "__main__":
    paragraph = "cat dog mouse cat rat cat mouse"
    for word, count in word_counts(paragraph).items():
        print(f"{word}: {count}")
```

### zad_5_6.py

5.6 — The program contains two dictionaries with personal data:

```python
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent



if __name__ == "__main__":
    basic_data = {'name': 'Barbara', 'age': 21}
    advanced_data = {'status': 'student', 'married': False, 'interest': ['reading', 'swimming']}
    person = basic_data.copy()
    person.update(advanced_data)
    for key, value in person.items():
        print(f"{key}: {value}")
```

### zad_5_7.py

5.7 — A program contains two functions:

```python
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

def hotel_list(hotels):
    return ",".join(hotel["name"] for hotel in hotels)


def avg_price(hotels):
    if not hotels:
        raise ValueError("Hotel list must not be empty")
    return round(sum(hotel["price"] for hotel in hotels) / len(hotels))

if __name__ == "__main__":
    hotels_in_Krakow = [{'name': 'Sky', 'price': 320.0}, {'name': 'Metropol', 'price': 480.0}, {'name': 'New Port', 'price': 420.0}, {'name': 'Aparthotel', 'price': 390.0}]
    hotels_in_Sopot = [{'name': 'Focus', 'price': 510.0}, {'name': 'Aqua', 'price': 345.0}, {'name': 'La Boutique', 'price': 390.0}, {'name': 'Marina', 'price': 410.0}]
    print("Hotels in Krakow:", hotel_list(hotels_in_Krakow))
    print("Average hotel price in Krakow:", avg_price(hotels_in_Krakow))
    print("Hotels in Sopot:", hotel_list(hotels_in_Sopot))
    print("Average hotel price in Sopot:", avg_price(hotels_in_Sopot))
    krakow_mean = sum(h["price"] for h in hotels_in_Krakow) / len(hotels_in_Krakow)
    sopot_mean = sum(h["price"] for h in hotels_in_Sopot) / len(hotels_in_Sopot)
    if krakow_mean < sopot_mean:
        print("Cheaper hotels in: Krakow")
    elif sopot_mean < krakow_mean:
        print("Cheaper hotels in: Sopot")
    else:
        print("Average hotel prices are equal")
```

### zad_5_8.py

5.8 — Write a program to calculate the total cost of a shopping cart using a price list.

```python
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent



if __name__ == "__main__":
    prices = {'milk': 1.49, 'butter': 2.09, 'juice': 1.19, 'bread': 1.99}
    cart = {'juice': 3, 'bread': 1, 'milk': 2}
    total = 0
    for product, quantity in cart.items():
        total += prices[product] * quantity
    print(f"Total cart cost: {total:.2f}")
```

### zad_5_9.py

5.9 — A traffic camera records passing vehicles. The camera saves their registration numbers in the file `vehicle.txt`. Write a program that calculates and prints how many registered cars come from each province of Poland. The list of provinces and the corresponding first letters of the vehicle registration numbers are contained in the file `province.csv`.

```python
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

import csv


def count_vehicles(province_file, vehicle_file):
    with open(province_file, "r", encoding="utf-8-sig", newline="") as file:
        provinces = {row["Letter"]: row["Name"] for row in csv.DictReader(file)}
    counts = {letter: 0 for letter in provinces}
    unknown = 0
    with open(vehicle_file, "r", encoding="utf-8") as file:
        for line in file:
            plate = line.strip().upper()
            if not plate:
                continue
            if plate[0] in counts:
                counts[plate[0]] += 1
            else:
                unknown += 1
    return provinces, counts, unknown

if __name__ == "__main__":
    provinces, counts, unknown = count_vehicles(BASE_DIR / "province.csv", BASE_DIR / "vehicle.txt")
    for letter, name in provinces.items():
        print(f"{name}: {counts[letter]}")
    print("Total:", sum(counts.values()))
    if unknown:
        print("Unknown province:", unknown)
```

### zad_5_11.py

5.11 — Write a program to record voting. Voting results are saved in the voting.json file with the structure below. The program takes a person's name from the keyboard and increases the number of votes for that person by 1. If this is a new person, they are added to the list with a vote count of 1. You can run the program multiple times to add additional votes to the json file.

```python
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

import json
import os
import tempfile


def record_vote(person_name, file_name):
    person_name = person_name.strip()
    if not person_name:
        raise ValueError("Name must not be empty")
    file_name = Path(file_name)
    try:
        with open(file_name, "r", encoding="utf-8") as file:
            votes = json.load(file)
    except FileNotFoundError:
        votes = {}
    if not isinstance(votes, dict) or any(type(count) is not int or count < 0 for count in votes.values()):
        raise ValueError("Invalid voting data")
    votes[person_name] = votes.get(person_name, 0) + 1
    temporary_name = None
    try:
        with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=file_name.parent,
                                         delete=False, suffix=".tmp") as file:
            temporary_name = file.name
            json.dump(votes, file, ensure_ascii=False, indent=4)
        os.replace(temporary_name, file_name)
    finally:
        if temporary_name is not None and os.path.exists(temporary_name):
            os.unlink(temporary_name)
    return votes

if __name__ == "__main__":
    person_name = input("Name of the person you are voting for: ")
    try:
        votes = record_vote(person_name, BASE_DIR / "voting.json")
    except (ValueError, OSError) as error:
        print(f"Vote not saved: {error}")
    else:
        for name, count in votes.items():
            print(f"{name}: {count}")
```

### zad_5_12.py

5.12 — Define a function that takes a string as input and uses a stack to reverse it. Then, write a program to reverse any text entered from the keyboard.

```python
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

import queue


def reverse_text(text):
    stack = queue.LifoQueue()
    for char in text:
        stack.put(char)
    result = ""
    while not stack.empty():
        result += stack.get()
    return result

if __name__ == "__main__":
    text = input("Enter text: ")
    print("Reversed:", reverse_text(text))
```

### zad_5_13.py

5.13 — Search the Internet and familiarise yourself with RPN (Reverse Polish Notation). Then, write a program that calculates RPN expressions. RPN can be conveniently evaluated using a stack structure. A user can enter from the keyboard any number, an operator (+ - \* / ) or the equal sign (=).

```python
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

import math


def process_token(stack, token):
    token = token.strip().replace("–", "-").replace("−", "-")
    if token == "=":
        if len(stack) != 1:
            raise ValueError("Exactly one final result is required")
        return stack.pop()
    if token in ("+", "-", "*", "/"):
        if len(stack) < 2:
            raise ValueError("Two operands are required")
        a, b = stack[-2], stack[-1]
        if token == "+":
            result = a + b
        elif token == "-":
            result = a - b
        elif token == "*":
            result = a * b
        else:
            if b == 0:
                raise ValueError("Cannot divide by zero")
            result = a / b
        if not math.isfinite(result):
            raise ValueError("Result is outside the supported range")
        stack[-2:] = [result]
    else:
        number = float(token)
        if not math.isfinite(number):
            raise ValueError("Enter a finite number")
        stack.append(number)
    return None


def evaluate_rpn(expression):
    stack = []
    tokens = expression.split()
    if not tokens or tokens[-1] != "=":
        raise ValueError("Expression must end with =")
    for token in tokens[:-1]:
        if token == "=":
            raise ValueError("= must occur only at the end")
        process_token(stack, token)
    return process_token(stack, "=")

if __name__ == "__main__":
    stack = []
    print("Enter one number or operator (+ - * /) at a time. Enter = to finish.")
    while True:
        token = input("RPN: ")
        try:
            result = process_token(stack, token)
        except ValueError as error:
            print(f"Error: {error}")
            continue
        if result is not None:
            print(f"Result: {result:g}")
            break
```

### zad_5_14.py

5.14 — Write a program that supports customer service in an office. Use the queue. Each new customer receives a ticket with an automatically assigned consecutive number and is added to the end of the queue. The next customer to be served is taken from the beginning of the queue.

```python
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

import queue

if __name__ == "__main__":
    customers = queue.Queue()
    next_ticket = 1
    while True:
        print("1. New customer\n2. Serve next customer\n0. Quit")
        choice = input("Select an option: ")
        if choice == "1":
            customers.put(next_ticket)
            print(f"Your ticket number: {next_ticket}")
            next_ticket += 1
        elif choice == "2":
            if customers.empty():
                print("No customers waiting")
            else:
                print(f"Now serving ticket number: {customers.get()}")
        elif choice == "0":
            break
        else:
            print("Invalid option")
```

### zad_5_16.py

5.16 — The computer.json file contains sample computer data. Open the json file in an editor and review its contents. Notice that the file contains a single dictionary of data.

```python
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

import json

if __name__ == "__main__":
    with open(BASE_DIR / "computer.json", "r", encoding="utf-8") as file:
        data = json.load(file)
    for key, value in data.items():
        print(key, ":", value)
```

### zad_5_17.py

5.17 — The cities.json file contains data about selected cities in Poland. Open the json file in an editor and review its contents. Notice that the file contains an array of dictionaries.

```python
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

import json

if __name__ == "__main__":
    with open(BASE_DIR / "cities.json", "r", encoding="utf-8") as file:
        data = json.load(file)
    for city in data:
        for key, value in city.items():
            print(key, ":", value)
        print()
```

### zad_5_18.py

5.18 — The file dogs.json contains data about dogs. Write a program that prints information about dogs younger than 5 years.

```python
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

import json

if __name__ == "__main__":
    with open(BASE_DIR / "dogs.json", "r", encoding="utf-8") as file:
        dogs = json.load(file)
    for dog in dogs:
        if dog["age"] < 5:
            for key, value in dog.items():
                print(f"{key}: {value}")
            print()
```

### zad_5_19.py

5.19 — The hotel's IT system contains a list of reserved rooms. The data is contained in the reservations.json file. Write a program that prints the summary information as stated below. Break your program into smaller parts defining functions.

```python
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

import json
from decimal import Decimal


def reservation_value(reservation):
    return reservation["nights"] * Decimal(str(reservation["price_per_night"]))


def reservation_summary(reservations):
    summary = {"rooms": len({r["room_number"] for r in reservations}),
               "paid_count": 0, "unpaid_count": 0,
               "paid_total": Decimal("0"), "unpaid_total": Decimal("0")}
    for reservation in reservations:
        if reservation["paid"]:
            summary["paid_count"] += 1
            summary["paid_total"] += reservation_value(reservation)
        else:
            summary["unpaid_count"] += 1
            summary["unpaid_total"] += reservation_value(reservation)
    return summary


def print_summary(summary):
    print("Number of rooms:", summary["rooms"])
    print("Number of paid reservations:", summary["paid_count"])
    print("Number of unpaid reservations:", summary["unpaid_count"])
    print(f'Total value of paid reservations: {summary["paid_total"]:.2f}')
    print(f'Total value of unpaid reservations: {summary["unpaid_total"]:.2f}')

if __name__ == "__main__":
    with open(BASE_DIR / "reservations.json", "r", encoding="utf-8") as file:
        data = json.load(file)
    print_summary(reservation_summary(data["reservations"]))
```

### zad_5_20.py

5.20 — The following program writes data to a json file. Analyze this program. Then, run the program and see if the json file is created. Display the created json file in the editor.

```python
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

import json

data = {'patient_record': {'patient_id': 'P001234', 'first_name': 'John', 'last_name': 'Doe', 'date_of_birth': '1985-05-15', 'gender': 'Male', 'contact_info': {'phone_number': '+1-555-123-4567', 'email': 'johndoe@example.com', 'address': {'street': '123 Main St', 'city': 'New York', 'state': 'NY', 'postal_code': '10001', 'country': 'USA'}}, 'medical_history': {'allergies': ['Penicillin', 'Peanuts'], 'current_medications': ['Lisinopril 10mg', 'Metformin 500mg'], 'past_illnesses': ['Hypertension', 'Type 2 Diabetes'], 'surgeries': [{'surgery_type': 'Appendectomy', 'date': '2015-08-20'}]}}}

if __name__ == "__main__":
    with open(BASE_DIR / "patient.json", "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=4)
    print("Data has been written to patient.json")
```

### zad_5_21.py

5.21 — Create a dictionary that describes your favorite book or movie with at least five key-value pairs. Then, create a program that writes the dictionary data to the favourite.json file.

```python
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

import json

if __name__ == "__main__":
    favourite = {"title": "Inception", "type": "movie", "director": "Christopher Nolan",
                 "year": 2010, "genre": "Science fiction", "lead_actor": "Leonardo DiCaprio"}
    with open(BASE_DIR / "favourite.json", "w", encoding="utf-8") as file:
        json.dump(favourite, file, ensure_ascii=False, indent=4)
    print("Saved favourite.json")
```

### zad_5_22.py

5.22 — Write a program that takes data from the keyboard about a purchased product:

```python
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

import json
import math


def input_paid():
    while True:
        answer = input("Paid? (yes/no): ").strip().lower()
        if answer in ("yes", "y", "tak", "t"):
            return True
        if answer in ("no", "n", "nie"):
            return False
        print("Enter yes or no")

if __name__ == "__main__":
    product = {}
    product["name"] = input("Product name: ")
    price = float(input("Price: "))
    if not math.isfinite(price) or price < 0:
        raise ValueError("Price must be finite and nonnegative")
    product["price"] = round(price, 2)
    product["paid"] = input_paid()
    with open(BASE_DIR / "product.json", "w", encoding="utf-8") as file:
        json.dump(product, file, ensure_ascii=False, indent=4, allow_nan=False)
    print("Saved product.json")
```

### zad_5_23.py

5.23 — The website <https://api.nbp.pl/en.html> contains data on exchange rates published by the National Bank of Poland. The service provides data both in json and xml formats. Display the last ten Euro exchange rates in json format in a web browser. Then, save the data to the `euro.json` file. Finally, write a program that displays the data from the `euro.json` file in the following format:

```python
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

import json


def print_rates(data):
    print(f'{"Date":16}{"Buying Rate":16}{"Selling Rate"}')
    print("=" * 48)
    for rate in data["rates"]:
        print(f'{rate["effectiveDate"]:16}{rate["bid"]:<16.4f}{rate["ask"]:.4f}')

if __name__ == "__main__":
    with open(BASE_DIR / "euro.json", "r", encoding="utf-8") as file:
        data = json.load(file)
    print_rates(data)
```

### download_euro.py

5.23 — ponowne pobranie 10 najnowszych notowań

```python
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

import json
from urllib.request import Request, urlopen

URL = "https://api.nbp.pl/api/exchangerates/rates/c/eur/last/10/?format=json"


def main():
    request = Request(URL, headers={"Accept": "application/json", "User-Agent": "Python exercise"})
    with urlopen(request, timeout=30) as response:
        data = json.load(response)
    if data.get("table") != "C" or data.get("code") != "EUR" or len(data.get("rates", [])) != 10:
        raise ValueError("Unexpected NBP response")
    with open(BASE_DIR / "euro.json", "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=4)
    print("Saved euro.json")


if __name__ == "__main__":
    main()
```

