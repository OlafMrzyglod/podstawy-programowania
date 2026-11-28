from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

import queue


def to_binary(number):
    if number < 0:
        raise ValueError("Enter a nonnegative integer")
    stack = queue.LifoQueue()
    if number == 0:
        stack.put(0)
    while number > 0:
        stack.put(number % 2)
        number //= 2
    result = ""
    while not stack.empty():
        result += str(stack.get())
    return result

if __name__ == "__main__":
    number = int(input("Natural number: "))
    print("Binary number:", to_binary(number))
