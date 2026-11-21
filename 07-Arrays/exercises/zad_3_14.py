def unique_elements(array):
    return [value for value in array if array.count(value) == 1]

if __name__ == "__main__":
    arr = [2, 3, 2, 5, 8, 1, 9, 8]
    print("Array:", *arr)
    print("Unique elements:", *unique_elements(arr))
