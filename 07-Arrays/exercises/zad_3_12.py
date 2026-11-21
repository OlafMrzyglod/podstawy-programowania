if __name__ == "__main__":
    first = [4, 36, 12, 28, 9, 44, 5]
    second = [5, 1, 36]
    print("Numbers absent from second array:", end=" ")
    for value in first:
        if value not in second:
            print(value, end=" ")
    print()
