def identity_matrix(n):
    return [[1 if row == column else 0 for column in range(n)] for row in range(n)]


def print_matrix(matrix):
    for row in matrix:
        print(*row)

if __name__ == "__main__":
    for size in (3, 5, 8):
        print(f"Identity matrix {size} x {size}:")
        print_matrix(identity_matrix(size))
        print()
