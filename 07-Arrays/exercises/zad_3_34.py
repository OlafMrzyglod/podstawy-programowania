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
