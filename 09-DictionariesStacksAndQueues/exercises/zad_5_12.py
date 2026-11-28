from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

import queue


def reverse_text(text):
    stack = queue.LifoQueue()
    for char in text:
        stack.put(char)
    result = ""
    while not stack.empty():
        result += stack.get()
    return result

if __name__ == "__main__":
    text = input("Enter text: ")
    print("Reversed:", reverse_text(text))
