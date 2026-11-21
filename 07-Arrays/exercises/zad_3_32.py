if __name__ == "__main__":
    array = [[0 for column in range(5)] for row in range(5)]
    for row in range(5):
        for column in range(5):
            array[row][column] = (row + 1) * (column + 1)
    for row in array:
        for value in row:
            print(f"{value:2d}", end=" ")
        print()
