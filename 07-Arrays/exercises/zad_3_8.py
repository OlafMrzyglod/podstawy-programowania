if __name__ == "__main__":
    arr = [15, 8, 31, 47, 2, 19]
    total = 0
    index = 0
    while index < len(arr):
        total += arr[index]
        index += 1
    print("Array:", *arr)
    print(f"Mean: {total / len(arr):.4f}")
