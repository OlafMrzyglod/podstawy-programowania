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
