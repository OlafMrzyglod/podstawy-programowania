def f(number, even):
    total = 0
    for digit in str(abs(number)):
        value = int(digit)
        if (value % 2 == 0) == even:
            total += value
    return total

if __name__ == "__main__":
    for args in ((3124, True), (3124, False), (20576, False), (20576, True), (13115, True)):
        print(f"f{args} = {f(*args)}")
