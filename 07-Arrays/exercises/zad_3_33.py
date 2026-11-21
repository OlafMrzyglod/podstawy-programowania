def find_extremes(array):
    smallest = largest = array[0][0]
    min_position = max_position = (1, 1)
    for row in range(len(array)):
        for column in range(len(array[row])):
            value = array[row][column]
            if value < smallest:
                smallest = value
                min_position = (row + 1, column + 1)
            if value > largest:
                largest = value
                max_position = (row + 1, column + 1)
    return smallest, min_position, largest, max_position

if __name__ == "__main__":
    array = [[-38, 19], [5, 40], [-7, 11], [29, 16]]
    smallest, min_position, largest, max_position = find_extremes(array)
    print(f"Minimum: {smallest}, row {min_position[0]}, column {min_position[1]}")
    print(f"Maximum: {largest}, row {max_position[0]}, column {max_position[1]}")
