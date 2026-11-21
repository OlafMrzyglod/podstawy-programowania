if __name__ == "__main__":
    arr = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
    for index in range(len(arr)):
        arr[index][index] = 1
    for row in arr:
        print(*row)
