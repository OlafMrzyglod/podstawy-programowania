def day_name(day_number):
    days = ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday")
    if not 1 <= day_number <= 7:
        raise ValueError("Day number must be between 1 and 7")
    return days[day_number - 1]

if __name__ == "__main__":
    for number in range(1,8):
        print(f"The name of day {number} in the week is {day_name(number)}")
