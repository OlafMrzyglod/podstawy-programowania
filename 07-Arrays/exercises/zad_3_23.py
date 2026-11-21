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
