def f(expression):
    expression = expression.replace(" ", "")
    if not expression or len(expression) % 2 == 0:
        raise ValueError("Use single digits separated by + or -")
    total = 0
    sign = 1
    for index, char in enumerate(expression):
        if index % 2 == 0:
            if char not in "0123456789":
                raise ValueError("Expected a single digit")
            total += sign * int(char)
        elif char == "+":
            sign = 1
        elif char == "-":
            sign = -1
        else:
            raise ValueError("Expected + or -")
    return total

if __name__ == "__main__":
    for expression in ("2+3", "3+8+1", "2+3-4+5-0"):
        print(f'f("{expression}") = {f(expression)}')
