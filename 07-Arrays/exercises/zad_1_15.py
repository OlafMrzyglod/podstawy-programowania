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
