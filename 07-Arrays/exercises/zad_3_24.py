import random


def rand_elem(array):
    if not array:
        raise ValueError("Array must not be empty")
    return random.choice(array)

if __name__ == "__main__":
    array = [15, 38, 7, 23, 14]
    for i in range(5):
        print(rand_elem(array))
