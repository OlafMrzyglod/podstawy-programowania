def create_2d_arr(x, y):
    if x < 0 or y < 0:
        raise ValueError("Dimensions must be nonnegative")
    return [[0 for column in range(y)] for row in range(x)]

if __name__ == "__main__":
    array = create_2d_arr(3, 5)
    for row in array:
        print(*row)
