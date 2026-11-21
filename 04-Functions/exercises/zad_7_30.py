def sum_natural(n):
    if n < 0:
        raise ValueError("n must be nonnegative")
    if n == 0:
        return 0
    return n + sum_natural(n - 1)

if __name__ == "__main__":
    print(f"Sum from 1 to 10: {sum_natural(10)}")
