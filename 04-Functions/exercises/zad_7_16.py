def f(n):
    if n < 1:
        raise ValueError("n must be at least 1")
    a, b = 0, 1
    for _ in range(n - 1):
        a, b = b, a + b
    return a

if __name__ == "__main__":
    print(f(5))
    print(f(9))
