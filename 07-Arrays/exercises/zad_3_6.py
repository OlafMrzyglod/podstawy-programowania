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
