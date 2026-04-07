from typing import List, Union

Number = Union[int, float]
Matrix = List[List[Number]]
Vector = List[Number]


def shape(matrix: Matrix) -> tuple[int, int]:
    if not matrix or not isinstance(matrix[0], list):
        raise ValueError("Input must be a non-empty 2D list")
    cols = len(matrix[0])
    if any(len(row) != cols for row in matrix):
        raise ValueError("All rows must have the same number of columns")
    return len(matrix), cols


def _same_shape(matrix_a: Matrix, matrix_b: Matrix) -> bool:
    return shape(matrix_a) == shape(matrix_b)


def display(matrix: Matrix) -> None:
    if matrix is None:
        return
    col_width = max(len(str(val)) for row in matrix for val in row)
    for row in matrix:
        print("  ".join(str(val).rjust(col_width) for val in row))


def get_submatrix(matrix: Matrix, i: int, j: int) -> Matrix:
    return [row[:j] + row[j + 1:] for row in (matrix[:i] + matrix[i + 1:])]


def minor(matrix: Matrix, i: int, j: int) -> Number:
    return determinant(get_submatrix(matrix, i, j))


def cofactor(matrix: Matrix, i: int, j: int) -> Number:
    return ((-1) ** (i + j)) * minor(matrix, i, j)


def add(matrix_a: Matrix, matrix_b: Matrix) -> Matrix:
    if not _same_shape(matrix_a, matrix_b):
        raise ValueError("Matrices must have the same dimensions")
    return [[matrix_a[i][j] + matrix_b[i][j]
             for j in range(len(matrix_a[0]))]
            for i in range(len(matrix_a))]


def sub(matrix_a: Matrix, matrix_b: Matrix) -> Matrix:
    if not _same_shape(matrix_a, matrix_b):
        raise ValueError("Matrices must have the same dimensions")
    return [[matrix_a[i][j] - matrix_b[i][j]
             for j in range(len(matrix_a[0]))]
            for i in range(len(matrix_a))]


def transpose(matrix: Matrix) -> Matrix:
    rows, cols = shape(matrix)
    return [[matrix[j][i] for j in range(rows)] for i in range(cols)]


def div(matrix_a: Matrix, matrix_b: Matrix) -> Matrix:
    if not _same_shape(matrix_a, matrix_b):
        raise ValueError("Matrices must have the same dimensions")
    for i in range(len(matrix_b)):
        for j in range(len(matrix_b[0])):
            if matrix_b[i][j] == 0:
                raise ZeroDivisionError(f"Division by zero at position ({i}, {j})")
    return [[round(matrix_a[i][j] / matrix_b[i][j], 2)
             for j in range(len(matrix_a[0]))]
            for i in range(len(matrix_a))]


def mul(matrix_a: Matrix, matrix_b: Matrix) -> Matrix:
    row_a, col_a = shape(matrix_a)
    row_b, col_b = shape(matrix_b)
    if col_a != row_b:
        raise ValueError(f"Inner dimensions must match: got {col_a} and {row_b}")
    return [[sum(matrix_a[i][k] * matrix_b[k][j] for k in range(col_a))
             for j in range(col_b)]
            for i in range(row_a)]


def dot(vector_a: Vector, vector_b: Vector) -> Number:
    if any(isinstance(v, list) for v in vector_a + vector_b):
        raise TypeError("dot() expects 1D vectors, not 2D matrices")
    if len(vector_a) != len(vector_b):
        raise ValueError("Vectors must be the same length for a dot product")
    return sum(vector_a[i] * vector_b[i] for i in range(len(vector_a)))


def determinant(matrix: Matrix) -> Number:
    rows, cols = shape(matrix)
    if rows != cols:
        raise ValueError("Matrix must be square")
    if rows == 1:
        return matrix[0][0]
    if rows == 2:
        return matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0]
    return sum(
        ((-1) ** j) * matrix[0][j] * determinant(get_submatrix(matrix, 0, j))
        for j in range(cols)
    )


def cross(vector_a: Vector, vector_b: Vector) -> Vector:
    if len(vector_a) != 3 or len(vector_b) != 3:
        raise ValueError("Cross product is only defined for 3D vectors")
    x = vector_a[1] * vector_b[2] - vector_a[2] * vector_b[1]
    y = vector_a[2] * vector_b[0] - vector_a[0] * vector_b[2]
    z = vector_a[0] * vector_b[1] - vector_a[1] * vector_b[0]
    return [x, y, z]


def inverse(matrix: Matrix) -> Matrix:
    rows, cols = shape(matrix)
    if rows != cols:
        raise ValueError("Matrix must be square")
    det = determinant(matrix)
    if det == 0:
        raise ValueError("Matrix is singular and cannot be inverted")
    if rows == 1:
        return [[1 / matrix[0][0]]]
    cofactor_matrix = [[((-1) ** (r + c)) * minor(matrix, r, c)
                        for c in range(cols)]
                       for r in range(rows)]
    adjugate = transpose(cofactor_matrix)
    return [[adjugate[r][c] / det for c in range(cols)] for r in range(rows)]