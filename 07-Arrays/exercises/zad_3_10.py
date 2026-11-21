def star(n):
    return "*" * n

if __name__ == "__main__":
    for number in [2, 6, 4, 9, 7]:
        print(f"{number}: {star(number)}")
