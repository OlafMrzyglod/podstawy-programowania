if __name__ == "__main__":
    arr = [15, 8, 31, 47, 2, 19]
    total = 0
    for value in arr:
        total += value
    print("Array:", *arr)
    print(f"Mean: {total / len(arr):.4f}")
