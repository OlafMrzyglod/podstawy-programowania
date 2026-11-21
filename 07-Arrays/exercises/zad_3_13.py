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
