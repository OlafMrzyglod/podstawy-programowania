def input_string(message):
    return input(message)


def input_integer(message):
    return int(input(message))


def input_real(message):
    return float(input(message))


def input_boolean(message):
    while True:
        answer = input(message).strip().lower()
        if answer == "y":
            return True
        if answer == "n":
            return False
        print("Enter y or n")
