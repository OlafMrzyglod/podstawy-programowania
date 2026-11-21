def even_first(array):
    even = []
    odd = []
    for number in array:
        if number % 2 == 0:
            even.append(number)
        else:
            odd.append(number)
    return even + odd

if __name__ == "__main__":
    arr = [7, 9, 2, 4, 5, 6]
    print("Before:", arr)
    arr = even_first(arr)
    print("After:", arr)
