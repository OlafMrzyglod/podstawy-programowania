def f(amount_to_pay):
    if amount_to_pay < 0:
        raise ValueError("Amount must be nonnegative")
    coins_5 = amount_to_pay // 5
    remaining = amount_to_pay % 5
    return coins_5 + remaining // 2 + remaining % 2

if __name__ == "__main__":
    for value in (23, 8, 2, 0):
        print(f"f({value}) = {f(value)}")
