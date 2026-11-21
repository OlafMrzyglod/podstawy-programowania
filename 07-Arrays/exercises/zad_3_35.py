def swap_columns(array):
    for row in array:
        if row:
            row[0], row[-1] = row[-1], row[0]
    return array

if __name__ == "__main__":
    array = [[1, 2, 3, 4, 5], [6, 7, 8, 9, 10], [11, 12, 13, 14, 15]]
    print("Before:")
    for row in array:
        print(*row)
    swap_columns(array)
    print("After:")
    for row in array:
        print(*row)
