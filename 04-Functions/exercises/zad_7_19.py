def f(number):
    digits = str(abs(number))
    total = 0
    for digit in digits:
        if digits.count(digit) > 1:
            total += int(digit)
    return total

if __name__ == "__main__":
    for number in (1027, 230335, 513553007):
        print(f"f({number}) = {f(number)}")
