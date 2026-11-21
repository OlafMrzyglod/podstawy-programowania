temperatures = [3, 7, 1, -2, 6, -4, 5, 1, 2, 3, 4, -1, 0, 2, -1, -2, 5, -2, 7, 2, -1, 4, 1, -4, 2, 3, 6, 7, 5, 7]

if __name__ == "__main__":
    measurements = len(temperatures)
    temp_total = 0
    for temp in temperatures:
        temp_total += temp
    avg_temp = temp_total / measurements
    negative_temp = 0
    index = 0
    while index < measurements:
        if temperatures[index] < 0:
            negative_temp += 1
        index += 1
    print("TEMPERATURE REPORT")
    print("Month: March")
    print("Number of measurements:", measurements)
    print(f"Average temperature in the month: {avg_temp:.2f}")
    print("Minimum temperature:", min(temperatures))
    print("Maximum temperature:", max(temperatures))
    print("Number of days with negative temperature:", negative_temp)
