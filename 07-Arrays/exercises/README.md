# ARRAYS — rozwiązania

Rozpakuj ZIP do jednego folderu i otwórz go w VS Code. Pliki MyArrays.py i MyText.py muszą znajdować się obok programów, które je importują.

Uruchom wybrany plik, np. na Windows `py zad_1_4.py`, a na macOS lub Linux `python3 zad_1_4.py`. Do wykresów potrzebny jest matplotlib. Zainstaluj go w interpreterze używanym do uruchamiania skryptów, np. `py -m pip install matplotlib` albo `python3 -m pip install matplotlib`.

Każdy plik odpowiada numerowi zadania w sekcji. Punkty 1.1–1.3, 1.14, 2.1 i 3.1 zawierają materiały do zapoznania się albo wyjaśnienia. Kod rozwiązań korzysta z list zgodnie z poleceniem. Sortowanie bąbelkowe porównuje sąsiadujące elementy i zamienia je miejscami, jeśli są w złej kolejności. Kolejne przejścia skracają nieposortowaną część listy.

## Przyjęte rozstrzygnięcia

- 1.11: w danych są 30 pomiarów dla marca. Raport korzysta dokładnie z tych danych, więc liczba pomiarów wynosi 30.
- 1.15 i 3.13: bubble_sort oraz bubblesort sortują przekazaną listę w miejscu i zwracają ją.
- 2.5 i 3.33: numery wierszy i miejsc/kolumn wypisywane użytkownikowi zaczynają się od 1.
- 3.14: „unikalne” oznacza występujące dokładnie jeden raz, zgodnie z przykładem.
- 3.20: druga największa liczba oznacza drugą różną wartość. Dla [8,8,7] wynikiem jest 7. Jeśli nie ma dwóch różnych wartości, funkcja zgłasza ValueError. Obliczenia MyArrays nie korzystają z min, max, sum, sorted, len ani biblioteki statistics. Mediana dla parzystej liczby elementów to średnia dwóch środkowych wartości. Lista wejściowa pozostaje dostępna w pierwotnej kolejności.
- 3.21, 3.23, 3.24 i 3.29 oraz 3.34–3.35: dane, których nie określono w poleceniu, dobrano przykładowo w kodzie.
- 3.23: wystarczy obecność każdej wartości pierwszej listy w drugiej. Liczba powtórzeń nie ma znaczenia.
- 3.25: sortowanie alfabetyczne pomija wielkość liter, aby uzyskać kolejność a, An, apple, away zgodną z przykładem. Przy równej długości słów zachowana jest ich kolejność w tekście.
- 3.27: użyto zakresu x od -100 do 100 zgodnie ze szkieletem zadania.
- 3.28: stopnie są przeliczane na radiany przed wywołaniem sin.
- 3.31: x oznacza liczbę wierszy, y liczbę kolumn. Każdy wiersz jest osobną listą.
- 3.32: poprawiono błędny zapis początkowej macierzy na macierz 5 × 5 wypełnioną zerami.

## Przykładowe wyniki

- 1.4: liczba elementów 5, pierwszy 2, drugi 3, ostatni 4, przedostatni 5, suma skrajnych 6, środkowy 7.
- 1.6: Monday, Thursday, Sunday.
- 1.10: 15 pytań, 10 odpowiedzi poprawnych, 5 błędnych, 66.67%.
- 1.11: średnia 2.20, minimum -4, maksimum 7, 8 dni z ujemną temperaturą.
- 1.12: Rent, 1000.
- 1.13: wartość całego magazynu 49748.75.
- 2.3: Food 810, Transport 230, Utilities 410. Tygodnie 350, 350, 380, 370. Miesiąc 1450.
- 2.5: 25 miejsc, 19 dostępnych i 6 zajętych. Miejsca (1,1) i (5,5) dostępne, (3,5) zajęte.
- 3.3: 3 liczby parzyste.
- 3.6: minimum -31, maksimum 47.
- 3.7–3.8: średnia 20.3333.
- 3.9: Celestyna.
- 3.12: 4,12,28,9,44.
- 3.14: 3,5,1,9.
- 3.20: druga największa 7, różnica 6, mediana 5, skrajne [2,8], napis 7-3-8-5-2.
- 3.30: suma ostatniej kolumny 17.
- 3.33: minimum -38 w wierszu 1, kolumnie 1; maksimum 40 w wierszu 2, kolumnie 2.

Sprawdzono składnię i uruchomienie wszystkich 56 plików Python, a także wyniki funkcji sortujących, statystycznych i macierzowych. Wykresy wygenerowano bez otwierania okien graficznych i sprawdzono ich podglądy PNG. Pliki wykres_3_26.png, wykres_3_27.png i wykres_3_28.png zawierają gotowe wykresy.

## Spis plików

- `zad_1_4.py` — An array contains values: 2, 3, 7, 5, 4. Write a program that prints:
- `zad_1_5.py` — An array contains values: 1, 2, 3, 4, 5. Write a program that modifies the array values. Print the array after each change.
- `zad_1_6.py` — Write a program that prints the name of the day of the week for a given day number. Then, using the defined function, print the name of the day of the week for the following day numbers: 1, 4, 7.
- `zad_1_7.py` — Write a program that prints a shopping list, each product on a separate line.
- `zad_1_8.py` — Write a program that prints a popular computer games, each game name on a separate line. Use the while statement. Additionally, number the list (print the next number before each list item) and sort the list alphabetically (use one of a Python built-in functions for sorting)
- `zad_1_9.py` — The list contains vehicle registration numbers in Poland. Cars from Krakow have numbers starting with the letters 'KR' or 'KK'. Write a program that prints car registration numbers from Krakow. Number the list printed.
- `zad_1_10.py` — The array contains the student's test results. A value of True indicates that the student answered the question correctly, while a value of False indicates an incorrect answer. Write a program that prints information about the test results:
- `zad_1_11.py` — The weather station measures temperature once a day. The measurement results for each day in March are stored in an array. Write a program that analyzes the temperature based on the observations from March and prints the following report:
- `zad_1_12.py` — Monthly expenses and their corresponding expense categories are included in the arrays below. Write a program that calculates which expense category was the most expensive.
- `zad_1_13.py` — The store has 10 types of goods in stock. The prices of the goods and the number of pieces of goods are given below. Write a program that calculates the value of all the goods available in the store.
- `zad_1_15.py` — Define a function that sorts an array of numbers using the bubble sort algorithm. Use the information in the pseudocode provided earlier. Then, write a program that sorts the following collections of data:
- `zad_1_16.py` — Programming languages ​​often provide built-in functions for sorting collections of data. Data can be sorted in ascending or descending order. Look at the list of built-in functions below and find the one that allows you to sort collections of data.
- `zad_2_2.py` — Tic-Tac-Toe is a simple yet fun game for two players. You play on a grid of nine squares arranged in three rows and three columns.
- `zad_2_3.py` — The data below represents monthly expenses divided into categories and weeks. Write a program that calculates and prints:
- `zad_2_4.py` — The data below contains weekly meal plan. Write a program that prints the weekly meal plan along with the day name as in the example below.
- `zad_2_5.py` — The data below represents a cinema's seating arrangement. Write a program that:
- `zad_2_6.py` — The following array represents a square matrix and contains values:
- `zad_3_2.py` — Try to create the following arrays. Then, print the created array content.
- `zad_3_3.py` — An array contains integer numbers: 34,7,19,4,21,8. Create a program that calculates and prints the number of even values in the array. Use the ‘while’ loop statement.
- `zad_3_4.py` — An array contains natural numbers: 15, 8, 31, 47, 2, 19. Create a program that prints the contents of the array in reverse order. Use any loop statement. Sample result:
- `zad_3_5.py` — Create a program that computes the second power of each array element. Sample result:
- `zad_3_6.py` — An array contains numbers: -15, 8, -31, 47, -2, 19. Create a program that finds and prints the maximum and minimum number. Do not use available functions.
- `zad_3_7.py` — An array contains values: 15, 8, 31, 47, 2, 19. Create a program that calculates and prints the array and the arithmetic mean of array values. Use the “for” loop statement.
- `zad_3_8.py` — An array contains values: 15, 8, 31, 47, 2, 19. Create a program that calculates and prints the array and the arithmetic mean of array values. Use the “while” loop statement.
- `zad_3_9.py` — An array contains a list of Polish names:
- `zad_3_10.py` — An array contains integer numbers: 2, 6, 4, 9, 7. Create a program that prints the array values graphically as below. Define a function star(n) that returns the given number of asterisks as a string. Use a defined function in the program.
- `zad_3_11.py` — Define a function compare(array1, array2) that returns True if both arrays are the same or False otherwise.  Two arrays are the same if they have the same number of elements and values of elements in cells of arrays with the same index are equal. Then create a program and try to compare the following arrays: 
- `zad_3_12.py` — Two arrays contain the following integer numbers [4,36,12,28,9,44,5] and [5,1,36]. Create a program that prints the numbers from the first array that do not appear in the second array.
- `zad_3_13.py` — Create a program that sorts elements of an array containing integer numbers. Apply the Bubble Sort sorting algorithm. Define a function bubblesort(array) that returns the sorted array. Try to sort and print any three arrays.
- `zad_3_14.py` — Create a program that prints all unique elements in an array. Sample result:
- `zad_3_15.py` — Define a function occurs(number, array) that returns True if a given number is present in an array. Then create a program that checks whether the number entered from the keyboard is present in the array [15, 38, 7, 23, 14]. Sample result:
- `zad_3_16.py` — A tuple in Python is an immutable, ordered collection of elements. Tuples are similar to lists, but unlike lists, once a tuple is created, its elements cannot be modified, added, or removed.
- `zad_3_17.py` — Write a program that prints the tuple (10,20,30,40,50) in reverse order. Sample result:
- `zad_3_18.py` — Write a program that for the tuple ("Seven", [10, 20, 30], (5, 15, 25)) prints values:
- `zad_3_19.py` — Write a program that counts the number of occurrences of any value from a tuple. Sample result:
- `MyArrays.py` — 3.20. Operacje na tablicach bez wbudowanych funkcji obliczeniowych
- `zad_3_20.py` — Create a module MyArrays containing functions to operate on an array of numbers:
- `zad_3_21.py` — Write a program that, for the given array of real numbers, prints the number of elements that are greater than the given value entered from the keyboard.
- `zad_3_22.py` — Write a program to separate even and odd numbers of a given array of integers. Put all even numbers first, and then odd numbers.
- `zad_3_23.py` — Write a program that checks whether the first array is a subset of the second one (whether all elements of the first array appear in the second array).
- `zad_3_24.py` — Define a function rand_elem(array) that returns a randomly selected array element. Using the function, print a few randomly selected array elements.
- `MyText.py` — 3.25. Operacje na tekście
- `zad_3_25.py` — A variable contains text:
- `zad_3_26.py` — Familiarise yourself with methods of visualizing data:
- `zad_3_27.py` — Write a program that draws the graph of the function f(x)=x<sup>2</sup>-3. Sample result:
- `zad_3_28.py` — Write a program that draws the function y = sin(x) for an angle value in the range 0-360 degrees.
- `zad_3_29.py` — A two-dimensional array of size 2 by 4 contains integer numbers. Create a program that prints array values in rows and columns.
- `zad_3_30.py` — A two-dimensional array contains the following numbers:
- `zad_3_31.py` — A function create_2d_arr(x,y) creates and returns two dimensional array with values of 0. Create a program and the function. Then create a two-dimensional array with dimensions of 3 by 5. print the created array.
- `zad_3_32.py` — An array contains values:
- `zad_3_33.py` — An array contains integer numbers:
- `zad_3_34.py` — A two-dimensional array of the size 3 by 5 contains integer numbers. Create a program that swaps the first and the last row. Print array values in rows and columns before and after changes.
- `zad_3_35.py` — A two-dimensional array of the size 3 by 5 contains integer numbers. Create a program that swaps the first and the last column. Print array values in rows and columns before and after changes.
- `zad_3_36.py` — In mathematics, a matrix is a rectangular array or table of numbers, symbols, or expressions, arranged in rows and columns, e.g.:
- `zad_3_37.py` — Create a function transpose_matrix(m) that returns transposed matrix m:
- `zad_3_38.py` — Create a function that convert two-dimensional (2D) array into 1D. Then create a program that prints 1D array for the following 2D arrays.
