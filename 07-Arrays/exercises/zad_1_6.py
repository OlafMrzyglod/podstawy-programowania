def weekday(n):
    weekdays = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    if not 1 <= n <= 7:
        raise ValueError("Day number must be between 1 and 7")
    return weekdays[n - 1]

if __name__ == "__main__":
    for n in (1, 4, 7):
        print(f"{n}: {weekday(n)}")
