if __name__ == "__main__":
    values = (50, 20, 40, 50, 30, 50)
    print("Tuple:", ",".join(str(value) for value in values))
    value = int(input("Value: "))
    print("Number of occurrences:", values.count(value))
