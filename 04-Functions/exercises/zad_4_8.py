def time_string(hours, minutes, time_format):
    if not 0 <= hours <= 23 or not 0 <= minutes <= 59:
        raise ValueError("Invalid hours or minutes")
    if time_format == "24":
        return f"{hours:02d}:{minutes:02d}"
    if time_format == "12":
        period = "am" if hours < 12 else "pm"
        hour = hours % 12 or 12
        return f"{hour}:{minutes:02d}{period}"
    raise ValueError("Time format must be '12' or '24'")

if __name__ == "__main__":
    cases = [(15, 38, "24"), (8, 3, "24"), (0, 5, "24"),
             (11, 15, "12"), (0, 7, "12"), (7, 30, "12"),
             (12, 46, "12"), (13, 10, "12"), (19, 2, "12")]
    for args in cases:
        print(f"time_string{args} = {time_string(*args)}")
