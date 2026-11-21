def flatten_array(array):
    result = []
    for row in array:
        for value in row:
            result.append(value)
    return result

if __name__ == "__main__":
    arrays = [[[2, 3], [1, 5]], [[5, 0, 3, 7, 5], [9, 0, 9, 1, 2]],
              [[2, 1], [3, 5], [7, 4], [2, 6]]]
    for array in arrays:
        print("2D:", array)
        print("1D:", flatten_array(array))
