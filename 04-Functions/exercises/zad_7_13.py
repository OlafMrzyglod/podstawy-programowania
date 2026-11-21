def f(n):
    result = ""
    for number in range(1, n + 1):
        result += str(number)
    return result

if __name__ == "__main__":
    print(f(11))
    print(f(4))
