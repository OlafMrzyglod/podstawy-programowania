import MyArrays

if __name__ == "__main__":
    array = [7, 3, 8, 5, 2]
    print("Numbers:", ",".join(str(value) for value in array))
    print("Second largest number:", MyArrays.second_largest(array))
    print("Difference between largest and smallest:", MyArrays.value_range(array))
    print("Median:", MyArrays.median(array))
    print("Smallest and largest number:", ",".join(str(value) for value in MyArrays.min_max(array)))
    print("Numbers as a string:", MyArrays.array_to_string(array))
