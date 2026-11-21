def count_greater(array, threshold):
    count = 0
    for value in array:
        if value > threshold:
            count += 1
    return count

if __name__ == "__main__":
    array = [1.5, -2.0, 7.25, 3.5, 0.0]
    threshold = float(input("Enter threshold: "))
    print("Array:", *array)
    print("Number of greater elements:", count_greater(array, threshold))
