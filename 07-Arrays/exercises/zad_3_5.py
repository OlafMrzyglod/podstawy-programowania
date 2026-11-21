if __name__ == "__main__":
    arr = [8, 2, 5, 1, 9]
    powers = []
    for value in arr:
        powers.append(value ** 2)
    print("Array:", *arr)
    print("2nd power:", *powers)
