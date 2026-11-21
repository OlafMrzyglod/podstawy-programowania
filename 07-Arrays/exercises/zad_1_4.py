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
