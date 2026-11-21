from number_range import in_range

if __name__ == "__main__":
    number = 7
    print(f"A number: {number}")
    answer = "yes" if in_range(number, 2, 15) else "no"
    print(f"Number {number} in the range <2,15>: {answer}")
