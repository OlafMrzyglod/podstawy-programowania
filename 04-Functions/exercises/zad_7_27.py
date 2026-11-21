def f(product_code):
    if len(product_code) != 4 or not product_code.isascii() or not product_code.isdigit():
        return False
    check_digit = sum(int(digit) for digit in product_code[:3]) % 7
    return check_digit == int(product_code[3])

if __name__ == "__main__":
    for code in ("1082", "2035", "1114", "7071"):
        print(f'f("{code}") = {f(code)}')
