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

## Kody rozwiązań

### zad_1_4.py

An array contains values: 2, 3, 7, 5, 4. Write a program that prints:

```python
if __name__ == "__main__":
    arr = [2, 3, 7, 5, 4]
    print("Array:", arr)
    print("Number of elements:", len(arr))
    print("First value:", arr[0])
    print("Second value:", arr[1])
    print("Last value:", arr[-1])
    print("Last but one value:", arr[len(arr) - 2])
    print("Sum of first and last:", arr[0] + arr[-1])
    print("Middle value:", arr[len(arr) // 2])
    for index in range(len(arr)):
        print(arr[index], end=" " if index < len(arr) - 1 else "\n")
```

### zad_1_5.py

An array contains values: 1, 2, 3, 4, 5. Write a program that modifies the array values. Print the array after each change.

```python
if __name__ == "__main__":
    arr = [1, 2, 3, 4, 5]
    print("Array:", arr)
    arr[0] -= 1
    print("Array:", arr)
    arr[-1] += 4
    print("Array:", arr)
    arr[len(arr) // 2] *= 2
    print("Array:", arr)
```

### zad_1_6.py

Write a program that prints the name of the day of the week for a given day number. Then, using the defined function, print the name of the day of the week for the following day numbers: 1, 4, 7.

```python
def weekday(n):
    weekdays = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    if not 1 <= n <= 7:
        raise ValueError("Day number must be between 1 and 7")
    return weekdays[n - 1]

if __name__ == "__main__":
    for n in (1, 4, 7):
        print(f"{n}: {weekday(n)}")
```

### zad_1_7.py

Write a program that prints a shopping list, each product on a separate line.

```python
if __name__ == "__main__":
    shopping_list = ['milk', 'bread', 'eggs', 'butter', 'cheese', 'tomatoes', 'potatoes', 'carrots', 'onions', 'garlic']
    for item in shopping_list:
        print(item)
```

### zad_1_8.py

Write a program that prints a popular computer games, each game name on a separate line. Use the while statement. Additionally, number the list (print the next number before each list item) and sort the list alphabetically (use one of a Python built-in functions for sorting)

```python
if __name__ == "__main__":
    computer_games = ['Minecraft', 'Fortnite', 'Cyberpunk 2077', 'The Witcher 3', 'League of Legends', 'Valorant', 'Grand Theft Auto V', 'Elden Ring', 'Apex Legends', 'Call of Duty: Warzone']
    computer_games = sorted(computer_games)
    index = 0
    while index < len(computer_games):
        print(f"{index + 1}. {computer_games[index]}")
        index += 1
```

### zad_1_9.py

The list contains vehicle registration numbers in Poland. Cars from Krakow have numbers starting with the letters 'KR' or 'KK'. Write a program that prints car registration numbers from Krakow. Number the list printed.

```python
if __name__ == "__main__":
    polish_license_plates = ['KR5233F', 'PO6987E', 'KR16179', 'BI7192L', 'KK12255', 'WA7930T', 'SK6922I', 'KK61108', 'KR90538', 'BI8052Q', 'KK54985', 'LU4864U']
    counter = 1
    for car_number in polish_license_plates:
        if car_number.startswith(("KR", "KK")):
            print(counter, car_number)
            counter += 1
```

### zad_1_10.py

The array contains the student's test results. A value of True indicates that the student answered the question correctly, while a value of False indicates an incorrect answer. Write a program that prints information about the test results:

```python
test_results = [False, True, False, True, True, True, True, False, True, True, False, True, True, True, False]

if __name__ == "__main__":
    question_number = len(test_results)
    correct_answers = 0
    for answer in test_results:
        if answer:
            correct_answers += 1
    incorrect_answers = question_number - correct_answers
    percentage = correct_answers / question_number * 100
    print("TEST STATISTICS")
    print("===============")
    print("Number of questions:", question_number)
    print("Number of correct answers:", correct_answers)
    print("Number of incorrect answers:", incorrect_answers)
    print(f"Percentage of correct answers: {percentage:.2f}%")
```

### zad_1_11.py

The weather station measures temperature once a day. The measurement results for each day in March are stored in an array. Write a program that analyzes the temperature based on the observations from March and prints the following report:

```python
temperatures = [3, 7, 1, -2, 6, -4, 5, 1, 2, 3, 4, -1, 0, 2, -1, -2, 5, -2, 7, 2, -1, 4, 1, -4, 2, 3, 6, 7, 5, 7]

if __name__ == "__main__":
    measurements = len(temperatures)
    temp_total = 0
    for temp in temperatures:
        temp_total += temp
    avg_temp = temp_total / measurements
    negative_temp = 0
    index = 0
    while index < measurements:
        if temperatures[index] < 0:
            negative_temp += 1
        index += 1
    print("TEMPERATURE REPORT")
    print("Month: March")
    print("Number of measurements:", measurements)
    print(f"Average temperature in the month: {avg_temp:.2f}")
    print("Minimum temperature:", min(temperatures))
    print("Maximum temperature:", max(temperatures))
    print("Number of days with negative temperature:", negative_temp)
```

### zad_1_12.py

Monthly expenses and their corresponding expense categories are included in the arrays below. Write a program that calculates which expense category was the most expensive.

```python
if __name__ == "__main__":
    categories = ['Food', 'Transport', 'Rent', 'Entertainment']
    expenses = [500, 150, 1000, 200]
    index = expenses.index(max(expenses))
    print(f"Most expensive category: {categories[index]} ({expenses[index]})")
```

### zad_1_13.py

The store has 10 types of goods in stock. The prices of the goods and the number of pieces of goods are given below. Write a program that calculates the value of all the goods available in the store.

```python
if __name__ == "__main__":
    product_prices = [2999.99, 149.99, 499.99, 89.99, 1199.99, 349.99, 189.99, 99.99, 249.99, 999.99]
    product_quantities = [5, 20, 10, 15, 7, 12, 25, 18, 9, 4]
    total = 0
    for index in range(len(product_prices)):
        total += product_prices[index] * product_quantities[index]
    print(f"Total stock value: {total:.2f}")
```

### zad_1_15.py

Define a function that sorts an array of numbers using the bubble sort algorithm. Use the information in the pseudocode provided earlier. Then, write a program that sorts the following collections of data:

```python
def bubble_sort(arr):
    for i in range(len(arr)):
        for j in range(len(arr) - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr

if __name__ == "__main__":
    car_fuel_consumption = [7.2, 6.8, 7.5, 7.0, 7.1, 6.9, 7.3]
    bank_transactions = [-150, -20, 300, -45, -60, 500, -120]
    for arr in (car_fuel_consumption, bank_transactions):
        print("Before:", arr)
        print("After:", bubble_sort(arr))
```

### zad_1_16.py

Programming languages ​​often provide built-in functions for sorting collections of data. Data can be sorted in ascending or descending order. Look at the list of built-in functions below and find the one that allows you to sort collections of data.

```python
if __name__ == "__main__":
    distances_traveled = [120, 150, 180, 90, 200, 175, 160]
    daily_temperatures = [16, 17, 15, 14, 18, 19, 17, 15, 16, 18]
    file_names = ['report.docx', 'presentation.pptx', 'data.csv', 'photo.jpg', 'notes.txt', 'invoice.pdf', 'resume.docx', 'budget.xlsx', 'meeting.mp4', 'schedule.pdf']
    print("Distances:", sorted(distances_traveled))
    print("Temperatures:", sorted(daily_temperatures, reverse=True))
    print("Files:", sorted(file_names))
```

### zad_2_2.py

Tic-Tac-Toe is a simple yet fun game for two players. You play on a grid of nine squares arranged in three rows and three columns.

```python
if __name__ == "__main__":
    tic_tac_toe_board = [['X', 'O', 'X'], [' ', 'X', 'O'], ['O', ' ', 'X']]
    for row in tic_tac_toe_board:
        for cell in row:
            print(cell, end=" ")
        print()
```

### zad_2_3.py

The data below represents monthly expenses divided into categories and weeks. Write a program that calculates and prints:

```python
monthly_expenses = [[200, 50, 100], [180, 60, 110], [220, 55, 105], [210, 65, 95]]

if __name__ == "__main__":
    category_totals = [0, 0, 0]
    week_totals = []
    month_total = 0
    for week in monthly_expenses:
        week_total = 0
        for category in range(len(week)):
            category_totals[category] += week[category]
            week_total += week[category]
        week_totals.append(week_total)
        month_total += week_total
    print("MONTHLY EXPENSES")
    print("----------------")
    for category, total in zip(("Food", "Transport", "Utilities"), category_totals):
        print(f"{category}: {total}")
    for index in range(len(week_totals)):
        print(f"Week {index + 1}: {week_totals[index]}")
    print("TOTAL:", month_total)
```

### zad_2_4.py

The data below contains weekly meal plan. Write a program that prints the weekly meal plan along with the day name as in the example below.

```python
meal_plan = [['Oatmeal', 'Grilled Chicken Salad', 'Spaghetti'], ['Pancakes', 'Sandwich', 'Steak'], ['Smoothie', 'Chicken Wrap', 'Salmon'], ['Eggs', 'Pasta', 'Soup'], ['Toast', 'Burrito', 'Pizza'], ['Cereal', 'Salad', 'Fish Tacos'], ['Bagel', 'Rice and Beans', 'Stir-fry']]

def weekday(n):
    weekdays = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    if not 1 <= n <= 7:
        raise ValueError("Day number must be between 1 and 7")
    return weekdays[n - 1]

def day_meal_plan(meal_plan, day_number):
    if not 1 <= day_number <= len(meal_plan):
        raise ValueError("Invalid day number")
    return ", ".join(meal_plan[day_number - 1])

if __name__ == "__main__":
    print("WEEKLY MEAL PLAN")
    print("(Breakfast, Lunch, Dinner)")
    print("==========================")
    for day in range(1, 8):
        print(f"{weekday(day)}: {day_meal_plan(meal_plan, day)}")
```

### zad_2_5.py

The data below represents a cinema's seating arrangement. Write a program that:

```python
cinema_seats = [['A', 'A', 'B', 'A', 'A'], ['A', 'B', 'B', 'A', 'A'], ['A', 'A', 'A', 'A', 'B'], ['B', 'A', 'A', 'A', 'A'], ['A', 'B', 'A', 'A', 'A']]

def seats_total(seats):
    return sum(len(row) for row in seats)


def seats_available(seats):
    return sum(row.count("A") for row in seats)


def seats_booked(seats):
    return sum(row.count("B") for row in seats)


def seat_status(seats, row, place):
    if not 1 <= row <= len(seats) or not 1 <= place <= len(seats[row - 1]):
        raise ValueError("Invalid seat coordinates")
    return "available" if seats[row - 1][place - 1] == "A" else "booked"

if __name__ == "__main__":
    print("CINEMA INFORMATION TABLE")
    print("Total seats:", seats_total(cinema_seats))
    print("Seats available:", seats_available(cinema_seats))
    print("Seats booked:", seats_booked(cinema_seats))
    for row, place in ((1, 1), (5, 5), (3, 5)):
        print(f"Seat in row {row}, place {place}: {seat_status(cinema_seats, row, place)}")
```

### zad_2_6.py

The following array represents a square matrix and contains values:

```python
if __name__ == "__main__":
    arr = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
    for index in range(len(arr)):
        arr[index][index] = 1
    for row in arr:
        print(*row)
```

### zad_3_2.py

Try to create the following arrays. Then, print the created array content.

```python
if __name__ == "__main__":
    import random

    arr1 = [3, 7, 1, 0, 4]
    arr2 = [[2, 3], [7, 1], [0, 4]]
    arr3 = [7 for i in range(5)]
    arr4 = [i for i in range(1, 10)]
    arr5 = [i * 2 for i in range(1, 10)]
    arr6 = [random.randint(1, 20) for i in range(10)]
    arr7 = [[] for i in range(5)]
    arr8 = [[1 for i in range(2)] for j in range(4)]
    arr9 = [[random.randint(1, 20) for i in range(3)] for j in range(5)]
    arr10 = [4, 0, 3]
    arr11 = [0 for i in range(15)]
    arr12 = [i for i in range(1, 31)]
    arr13 = [random.randint(0, 1) for i in range(20)]
    arr14 = [[False for i in range(2)] for j in range(5)]
    arrays = [arr1, arr2, arr3, arr4, arr5, arr6, arr7, arr8, arr9, arr10, arr11, arr12, arr13, arr14]
    for index, arr in enumerate(arrays, 1):
        print(f"arr{index} = {arr}")
```

### zad_3_3.py

An array contains integer numbers: 34,7,19,4,21,8. Create a program that calculates and prints the number of even values in the array. Use the ‘while’ loop statement.

```python
if __name__ == "__main__":
    arr = [34, 7, 19, 4, 21, 8]
    count = 0
    index = 0
    while index < len(arr):
        if arr[index] % 2 == 0:
            count += 1
        index += 1
    print("Even values:", count)
```

### zad_3_4.py

An array contains natural numbers: 15, 8, 31, 47, 2, 19. Create a program that prints the contents of the array in reverse order. Use any loop statement. Sample result:

```python
if __name__ == "__main__":
    arr = [15, 8, 31, 47, 2, 19]
    print("Existed array:", *arr)
    print("Reverse array:", end=" ")
    for index in range(len(arr) - 1, -1, -1):
        print(arr[index], end=" ")
    print()
```

### zad_3_5.py

Create a program that computes the second power of each array element. Sample result:

```python
if __name__ == "__main__":
    arr = [8, 2, 5, 1, 9]
    powers = []
    for value in arr:
        powers.append(value ** 2)
    print("Array:", *arr)
    print("2nd power:", *powers)
```

### zad_3_6.py

An array contains numbers: -15, 8, -31, 47, -2, 19. Create a program that finds and prints the maximum and minimum number. Do not use available functions.

```python
if __name__ == "__main__":
    arr = [-15, 8, -31, 47, -2, 19]
    smallest = arr[0]
    largest = arr[0]
    for value in arr:
        if value < smallest:
            smallest = value
        if value > largest:
            largest = value
    print("Minimum:", smallest)
    print("Maximum:", largest)
```

### zad_3_7.py

An array contains values: 15, 8, 31, 47, 2, 19. Create a program that calculates and prints the array and the arithmetic mean of array values. Use the “for” loop statement.

```python
if __name__ == "__main__":
    arr = [15, 8, 31, 47, 2, 19]
    total = 0
    for value in arr:
        total += value
    print("Array:", *arr)
    print(f"Mean: {total / len(arr):.4f}")
```

### zad_3_8.py

An array contains values: 15, 8, 31, 47, 2, 19. Create a program that calculates and prints the array and the arithmetic mean of array values. Use the “while” loop statement.

```python
if __name__ == "__main__":
    arr = [15, 8, 31, 47, 2, 19]
    total = 0
    index = 0
    while index < len(arr):
        total += arr[index]
        index += 1
    print("Array:", *arr)
    print(f"Mean: {total / len(arr):.4f}")
```

### zad_3_9.py

An array contains a list of Polish names:

```python
if __name__ == "__main__":
    names = ["Genowefa", "Onufry", "Celestyna", "Alojzy", "Pankracy"]
    longest = names[0]
    for name in names:
        if len(name) > len(longest):
            longest = name
    print("Names:", *names)
    print("Longest name:", longest)
```

### zad_3_10.py

An array contains integer numbers: 2, 6, 4, 9, 7. Create a program that prints the array values graphically as below. Define a function star(n) that returns the given number of asterisks as a string. Use a defined function in the program.

```python
def star(n):
    return "*" * n

if __name__ == "__main__":
    for number in [2, 6, 4, 9, 7]:
        print(f"{number}: {star(number)}")
```

### zad_3_11.py

Define a function compare(array1, array2) that returns True if both arrays are the same or False otherwise.  Two arrays are the same if they have the same number of elements and values of elements in cells of arrays with the same index are equal. Then create a program and try to compare the following arrays: 

```python
def compare(array1, array2):
    if len(array1) != len(array2):
        return False
    for index in range(len(array1)):
        if array1[index] != array2[index]:
            return False
    return True

if __name__ == "__main__":
    pairs = [(["water", "book", "sky"], ["water", "book", "sky"]),
             ([True, False], [True, False, True]), ([5, 3, 1], [5, 3, 1]),
             ([3, 2, 1], [3, 2])]
    for first, second in pairs:
        print("Array1:", *first)
        print("Array2:", *second)
        result = "arrays are the same" if compare(first, second) else "arrays are different"
        print("Comparison:", result)
```

### zad_3_12.py

Two arrays contain the following integer numbers [4,36,12,28,9,44,5] and [5,1,36]. Create a program that prints the numbers from the first array that do not appear in the second array.

```python
if __name__ == "__main__":
    first = [4, 36, 12, 28, 9, 44, 5]
    second = [5, 1, 36]
    print("Numbers absent from second array:", end=" ")
    for value in first:
        if value not in second:
            print(value, end=" ")
    print()
```

### zad_3_13.py

Create a program that sorts elements of an array containing integer numbers. Apply the Bubble Sort sorting algorithm. Define a function bubblesort(array) that returns the sorted array. Try to sort and print any three arrays.

```python
def bubblesort(arr):
    for i in range(len(arr)):
        for j in range(len(arr) - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr

if __name__ == "__main__":
    for array in ([5, 1, 4, 2, 8], [-3, 0, -10, 7], [2, 2, 1, 5]):
        print("Before:", array)
        print("After:", bubblesort(array))
```

### zad_3_14.py

Create a program that prints all unique elements in an array. Sample result:

```python
def unique_elements(array):
    return [value for value in array if array.count(value) == 1]

if __name__ == "__main__":
    arr = [2, 3, 2, 5, 8, 1, 9, 8]
    print("Array:", *arr)
    print("Unique elements:", *unique_elements(arr))
```

### zad_3_15.py

Define a function occurs(number, array) that returns True if a given number is present in an array. Then create a program that checks whether the number entered from the keyboard is present in the array [15, 38, 7, 23, 14]. Sample result:

```python
def occurs(number, array):
    return number in array

if __name__ == "__main__":
    array = [15, 38, 7, 23, 14]
    number = int(input("Number: "))
    print("Array:", *array)
    if occurs(number, array):
        print(f"Result: number {number} appears in the array")
    else:
        print(f"Result: number {number} does not appear in the array")
```

### zad_3_16.py

A tuple in Python is an immutable, ordered collection of elements. Tuples are similar to lists, but unlike lists, once a tuple is created, its elements cannot be modified, added, or removed.

```python
if __name__ == "__main__":
    word = ("computation",)
    print(word)
    print(type(word))
```

### zad_3_17.py

Write a program that prints the tuple (10,20,30,40,50) in reverse order. Sample result:

```python
if __name__ == "__main__":
    values = (10, 20, 30, 40, 50)
    print("Tuple:", ",".join(str(value) for value in values))
    print("Reverse order:", ",".join(str(value) for value in values[::-1]))
```

### zad_3_18.py

Write a program that for the tuple ("Seven", [10, 20, 30], (5, 15, 25)) prints values:

```python
if __name__ == "__main__":
    values = ("Seven", [10, 20, 30], (5, 15, 25))
    print(values[0])
    print(values[1][2])
```

### zad_3_19.py

Write a program that counts the number of occurrences of any value from a tuple. Sample result:

```python
if __name__ == "__main__":
    values = (50, 20, 40, 50, 30, 50)
    print("Tuple:", ",".join(str(value) for value in values))
    value = int(input("Value: "))
    print("Number of occurrences:", values.count(value))
```

### MyArrays.py

3.20. Operacje na tablicach bez wbudowanych funkcji obliczeniowych

```python
def second_largest(array):
    largest = None
    second = None
    for value in array:
        if largest is None or value > largest:
            second = largest
            largest = value
        elif value != largest and (second is None or value > second):
            second = value
    if second is None:
        raise ValueError("At least two distinct values are required")
    return second


def min_max(array):
    if not array:
        raise ValueError("Array must not be empty")
    smallest = array[0]
    largest = array[0]
    for value in array:
        if value < smallest:
            smallest = value
        if value > largest:
            largest = value
    return [smallest, largest]


def value_range(array):
    extremes = min_max(array)
    return extremes[1] - extremes[0]


def median(array):
    if not array:
        raise ValueError("Array must not be empty")
    ordered = []
    count = 0
    for value in array:
        ordered.append(value)
        count += 1
    i = 0
    while i < count:
        j = 0
        while j < count - i - 1:
            if ordered[j] > ordered[j + 1]:
                ordered[j], ordered[j + 1] = ordered[j + 1], ordered[j]
            j += 1
        i += 1
    middle = count // 2
    if count % 2 == 1:
        return ordered[middle]
    return (ordered[middle - 1] + ordered[middle]) / 2


def array_to_string(array):
    result = ""
    separator = ""
    for value in array:
        result += f"{separator}{value}"
        separator = "-"
    return result
```

### zad_3_20.py

Create a module MyArrays containing functions to operate on an array of numbers:

```python
import MyArrays

if __name__ == "__main__":
    array = [7, 3, 8, 5, 2]
    print("Numbers:", ",".join(str(value) for value in array))
    print("Second largest number:", MyArrays.second_largest(array))
    print("Difference between largest and smallest:", MyArrays.value_range(array))
    print("Median:", MyArrays.median(array))
    print("Smallest and largest number:", ",".join(str(value) for value in MyArrays.min_max(array)))
    print("Numbers as a string:", MyArrays.array_to_string(array))
```

### zad_3_21.py

Write a program that, for the given array of real numbers, prints the number of elements that are greater than the given value entered from the keyboard.

```python
def count_greater(array, threshold):
    count = 0
    for value in array:
        if value > threshold:
            count += 1
    return count

if __name__ == "__main__":
    array = [1.5, -2.0, 7.25, 3.5, 0.0]
    threshold = float(input("Enter threshold: "))
    print("Array:", *array)
    print("Number of greater elements:", count_greater(array, threshold))
```

### zad_3_22.py

Write a program to separate even and odd numbers of a given array of integers. Put all even numbers first, and then odd numbers.

```python
def even_first(array):
    even = []
    odd = []
    for number in array:
        if number % 2 == 0:
            even.append(number)
        else:
            odd.append(number)
    return even + odd

if __name__ == "__main__":
    arr = [7, 9, 2, 4, 5, 6]
    print("Before:", arr)
    arr = even_first(arr)
    print("After:", arr)
```

### zad_3_23.py

Write a program that checks whether the first array is a subset of the second one (whether all elements of the first array appear in the second array).

```python
def is_subset(array1, array2):
    for value in array1:
        if value not in array2:
            return False
    return True

if __name__ == "__main__":
    first = [2, 4]
    second = [1, 2, 3, 4, 5]
    print("First array:", first)
    print("Second array:", second)
    print("First is a subset of second:", is_subset(first, second))
```

### zad_3_24.py

Define a function rand_elem(array) that returns a randomly selected array element. Using the function, print a few randomly selected array elements.

```python
import random


def rand_elem(array):
    if not array:
        raise ValueError("Array must not be empty")
    return random.choice(array)

if __name__ == "__main__":
    array = [15, 38, 7, 23, 14]
    for _ in range(5):
        print(rand_elem(array))
```

### MyText.py

3.25. Operacje na tekście

```python
def word_count(text):
    return len(text.split())


def words_by_length(text):
    return sorted(text.split(), key=len, reverse=True)


def words_alphabetically(text):
    return sorted(text.split(), key=str.casefold)
```

### zad_3_25.py

A variable contains text:

```python
import MyText

if __name__ == "__main__":
    text = "An apple a day keeps the doctor away"
    print("Text:", text)
    print("Number of words:", MyText.word_count(text))
    print("Words from the longest:", ",".join(MyText.words_by_length(text)))
    print("Words ordered alphabetically:", ",".join(MyText.words_alphabetically(text)))
```

### zad_3_26.py

Familiarise yourself with methods of visualizing data:

```python
import matplotlib.pyplot as plt


def draw_chart():
    xpoints = [1, 8]
    ypoints = [3, 10]
    plt.figure()
    plt.plot(xpoints, ypoints, marker="o")
    plt.xlabel("x")
    plt.ylabel("y")
    plt.title("Line from (1, 3) to (8, 10)")
    plt.grid(True)
    plt.tight_layout()

if __name__ == "__main__":
    draw_chart()
    plt.show()
```

### zad_3_27.py

Write a program that draws the graph of the function f(x)=x<sup>2</sup>-3. Sample result:

```python
import matplotlib.pyplot as plt


def draw_chart():
    x = []
    y = []
    for number in range(-100, 101):
        x.append(number)
    for number in x:
        y.append(number ** 2 - 3)
    plt.figure()
    plt.plot(x, y)
    plt.xlabel("x")
    plt.ylabel("f(x)")
    plt.title("f(x) = x² - 3")
    plt.grid(True)
    plt.tight_layout()

if __name__ == "__main__":
    draw_chart()
    plt.show()
```

### zad_3_28.py

Write a program that draws the function y = sin(x) for an angle value in the range 0-360 degrees.

```python
import math
import matplotlib.pyplot as plt


def draw_chart():
    angles = list(range(361))
    values = [math.sin(math.radians(angle)) for angle in angles]
    plt.figure()
    plt.plot(angles, values)
    plt.xticks([0, 90, 180, 270, 360])
    plt.xlabel("Angle (degrees)")
    plt.ylabel("sin(x)")
    plt.title("y = sin(x)")
    plt.grid(True)
    plt.tight_layout()

if __name__ == "__main__":
    draw_chart()
    plt.show()
```

### zad_3_29.py

A two-dimensional array of size 2 by 4 contains integer numbers. Create a program that prints array values in rows and columns.

```python
if __name__ == "__main__":
    array = [[1, 2, 3, 4], [5, 6, 7, 8]]
    for row in array:
        print(*row)
```

### zad_3_30.py

A two-dimensional array contains the following numbers:

```python
if __name__ == "__main__":
    array = [[7, 3, 7, 9, 0], [2, 9, 0, 1, 5],
             [3, 8, 6, 4, 7], [8, 7, 1, 1, 5]]
    total = 0
    for row in array:
        total += row[-1]
    print("Sum of the last column:", total)
```

### zad_3_31.py

A function create_2d_arr(x,y) creates and returns two dimensional array with values of 0. Create a program and the function. Then create a two-dimensional array with dimensions of 3 by 5. print the created array.

```python
def create_2d_arr(x, y):
    if x < 0 or y < 0:
        raise ValueError("Dimensions must be nonnegative")
    return [[0 for column in range(y)] for row in range(x)]

if __name__ == "__main__":
    array = create_2d_arr(3, 5)
    for row in array:
        print(*row)
```

### zad_3_32.py

An array contains values:

```python
if __name__ == "__main__":
    array = [[0 for column in range(5)] for row in range(5)]
    for row in range(5):
        for column in range(5):
            array[row][column] = (row + 1) * (column + 1)
    for row in array:
        for value in row:
            print(f"{value:2d}", end=" ")
        print()
```

### zad_3_33.py

An array contains integer numbers:

```python
def find_extremes(array):
    smallest = largest = array[0][0]
    min_position = max_position = (1, 1)
    for row in range(len(array)):
        for column in range(len(array[row])):
            value = array[row][column]
            if value < smallest:
                smallest = value
                min_position = (row + 1, column + 1)
            if value > largest:
                largest = value
                max_position = (row + 1, column + 1)
    return smallest, min_position, largest, max_position

if __name__ == "__main__":
    array = [[-38, 19], [5, 40], [-7, 11], [29, 16]]
    smallest, min_position, largest, max_position = find_extremes(array)
    print(f"Minimum: {smallest}, row {min_position[0]}, column {min_position[1]}")
    print(f"Maximum: {largest}, row {max_position[0]}, column {max_position[1]}")
```

### zad_3_34.py

A two-dimensional array of the size 3 by 5 contains integer numbers. Create a program that swaps the first and the last row. Print array values in rows and columns before and after changes.

```python
def swap_rows(array):
    if array:
        array[0], array[-1] = array[-1], array[0]
    return array

if __name__ == "__main__":
    array = [[1, 2, 3, 4, 5], [6, 7, 8, 9, 10], [11, 12, 13, 14, 15]]
    print("Before:")
    for row in array:
        print(*row)
    swap_rows(array)
    print("After:")
    for row in array:
        print(*row)
```

### zad_3_35.py

A two-dimensional array of the size 3 by 5 contains integer numbers. Create a program that swaps the first and the last column. Print array values in rows and columns before and after changes.

```python
def swap_columns(array):
    for row in array:
        if row:
            row[0], row[-1] = row[-1], row[0]
    return array

if __name__ == "__main__":
    array = [[1, 2, 3, 4, 5], [6, 7, 8, 9, 10], [11, 12, 13, 14, 15]]
    print("Before:")
    for row in array:
        print(*row)
    swap_columns(array)
    print("After:")
    for row in array:
        print(*row)
```

### zad_3_36.py

In mathematics, a matrix is a rectangular array or table of numbers, symbols, or expressions, arranged in rows and columns, e.g.:

```python
def identity_matrix(n):
    return [[1 if row == column else 0 for column in range(n)] for row in range(n)]


def print_matrix(matrix):
    for row in matrix:
        print(*row)

if __name__ == "__main__":
    for size in (3, 5, 8):
        print(f"Identity matrix {size} x {size}:")
        print_matrix(identity_matrix(size))
        print()
```

### zad_3_37.py

Create a function transpose_matrix(m) that returns transposed matrix m:

```python
def transpose_matrix(m):
    if not m:
        return []
    columns = len(m[0])
    if any(len(row) != columns for row in m):
        raise ValueError("Matrix must be rectangular")
    result = []
    for column in range(columns):
        result.append([row[column] for row in m])
    return result

if __name__ == "__main__":
    matrices = [[[1, 2, 3], [4, 5, 6], [7, 8, 9]],
                [[1, 2, 3, 4, 5], [6, 7, 8, 9, 0]], [[5, 6, 7, 8]]]
    for matrix in matrices:
        print("Original:")
        for row in matrix:
            print(*row)
        print("Transposed:")
        for row in transpose_matrix(matrix):
            print(*row)
```

### zad_3_38.py

Create a function that convert two-dimensional (2D) array into 1D. Then create a program that prints 1D array for the following 2D arrays.

```python
def flatten_array(array):
    result = []
    for row in array:
        for value in row:
            result.append(value)
    return result

if __name__ == "__main__":
    arrays = [[[2, 3], [1, 5]], [[5, 0, 3, 7, 5], [9, 0, 9, 1, 2]],
              [[2, 1], [3, 5], [7, 4], [2, 6]]]
    for array in arrays:
        print("2D:", array)
        print("1D:", flatten_array(array))
```

