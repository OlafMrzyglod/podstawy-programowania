if __name__ == "__main__":
    arr = [1, 2, 3, 4, 5]
    print("Array:", arr)
    arr[0] -= 1
    print("Array:", arr)
    arr[-1] += 4
    print("Array:", arr)
    arr[len(arr) // 2] *= 2
    print("Array:", arr)
