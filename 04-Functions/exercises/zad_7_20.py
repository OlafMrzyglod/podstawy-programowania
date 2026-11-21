def f(n):
    if n < 1:
        raise ValueError("n must be at least 1")
    found = 0
    candidate = 1
    while found < n:
        candidate += 1
        prime = True
        divisor = 2
        while divisor * divisor <= candidate:
            if candidate % divisor == 0:
                prime = False
                break
            divisor += 1
        if prime:
            found += 1
    return candidate

if __name__ == "__main__":
    print(f(1))
    print(f(5))
