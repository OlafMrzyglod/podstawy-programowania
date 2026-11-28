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
