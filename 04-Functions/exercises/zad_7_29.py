def factorial(n):
    if n < 0:
        raise ValueError("n must be nonnegative")
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)

if __name__ == "__main__":
    print(f"5! = {factorial(5)}")
