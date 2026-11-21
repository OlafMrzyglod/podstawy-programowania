if __name__ == "__main__":
    values = (10, 20, 30, 40, 50)
    print("Tuple:", ",".join(str(value) for value in values))
    print("Reverse order:", ",".join(str(value) for value in values[::-1]))
