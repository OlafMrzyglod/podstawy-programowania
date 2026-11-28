from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

import math


def process_token(stack, token):
    token = token.strip().replace("–", "-").replace("−", "-")
    if token == "=":
        if len(stack) != 1:
            raise ValueError("Exactly one final result is required")
        return stack.pop()
    if token in ("+", "-", "*", "/"):
        if len(stack) < 2:
            raise ValueError("Two operands are required")
        a, b = stack[-2], stack[-1]
        if token == "+":
            result = a + b
        elif token == "-":
            result = a - b
        elif token == "*":
            result = a * b
        else:
            if b == 0:
                raise ValueError("Cannot divide by zero")
            result = a / b
        if not math.isfinite(result):
            raise ValueError("Result is outside the supported range")
        stack[-2:] = [result]
    else:
        number = float(token)
        if not math.isfinite(number):
            raise ValueError("Enter a finite number")
        stack.append(number)
    return None


def evaluate_rpn(expression):
    stack = []
    tokens = expression.split()
    if not tokens or tokens[-1] != "=":
        raise ValueError("Expression must end with =")
    for token in tokens[:-1]:
        if token == "=":
            raise ValueError("= must occur only at the end")
        process_token(stack, token)
    return process_token(stack, "=")

if __name__ == "__main__":
    stack = []
    print("Enter one number or operator (+ - * /) at a time. Enter = to finish.")
    while True:
        token = input("RPN: ")
        try:
            result = process_token(stack, token)
        except ValueError as error:
            print(f"Error: {error}")
            continue
        if result is not None:
            print(f"Result: {result:g}")
            break
