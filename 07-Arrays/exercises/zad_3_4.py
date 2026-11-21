if __name__ == "__main__":
    arr = [15, 8, 31, 47, 2, 19]
    print("Existed array:", *arr)
    print("Reverse array:", end=" ")
    for index in range(len(arr) - 1, -1, -1):
        print(arr[index], end=" ")
    print()
