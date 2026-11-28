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
