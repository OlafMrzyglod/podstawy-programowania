def f(binary_number):
    return bool(binary_number) and all(char in "01" for char in binary_number)

if __name__ == "__main__":
    for value in ("101101", "1311a10100"):
        print(f'f("{value}") = {f(value)}')
