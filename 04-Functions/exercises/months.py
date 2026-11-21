def month(n):
    names = ("January", "February", "March", "April", "May", "June",
             "July", "August", "September", "October", "November", "December")
    if not 1 <= n <= 12:
        raise ValueError("Month number must be between 1 and 12")
    return names[n - 1]
