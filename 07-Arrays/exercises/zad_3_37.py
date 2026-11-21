def transpose_matrix(m):
    if not m:
        return []
    columns = len(m[0])
    if any(len(row) != columns for row in m):
        raise ValueError("Matrix must be rectangular")
    result = []
    for column in range(columns):
        result.append([row[column] for row in m])
    return result

if __name__ == "__main__":
    matrices = [[[1, 2, 3], [4, 5, 6], [7, 8, 9]],
                [[1, 2, 3, 4, 5], [6, 7, 8, 9, 0]], [[5, 6, 7, 8]]]
    for matrix in matrices:
        print("Original:")
        for row in matrix:
            print(*row)
        print("Transposed:")
        for row in transpose_matrix(matrix):
            print(*row)
