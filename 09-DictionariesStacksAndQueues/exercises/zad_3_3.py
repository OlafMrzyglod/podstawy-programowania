from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

import queue


def brackets_ok(expression):
    stack = queue.LifoQueue()
    matching = { ")": "(", "]": "[", "}": "{" }
    for char in expression:
        if char in "([{":
            stack.put(char)
        elif char in matching:
            if stack.empty() or stack.get() != matching[char]:
                return False
    return stack.empty()

if __name__ == "__main__":
    expressions = ["[(2+3)*4+5]/6-{(7*8)+[4]}", "[(2+3]/4)", "(2-3*4+(5/6)"]
    for expression in expressions:
        print(expression, "->", brackets_ok(expression))
