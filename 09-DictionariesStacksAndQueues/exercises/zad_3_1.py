from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

import queue

if __name__ == "__main__":
    numbers = queue.LifoQueue()
    for number in (2, 3, 7, 4, 1, 9, 8):
        numbers.put(number)
    last_two_sum = numbers.get() + numbers.get()
    print("Sum of the last two numbers:", last_two_sum)
    total = 0
    while not numbers.empty():
        total += numbers.get()
    print("Sum of remaining numbers:", total)
