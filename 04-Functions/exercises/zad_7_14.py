def f(number1, number2, operator):
    if operator == "+":
        return number1 + number2
    if operator == "-":
        return number1 - number2
    if operator == "*":
        return number1 * number2
    if operator == "%":
        return number1 % number2
    if operator == "**":
        return number1 ** number2
    raise ValueError("Unsupported operator")

if __name__ == "__main__":
    for operator in ("+", "%", "**", "*", "-"):
        print(f"2 {operator} 3 = {f(2, 3, operator)}")
