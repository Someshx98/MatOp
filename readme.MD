# MatOp — Matrix Operations Library

A pure Python library for common matrix and vector operations with no external dependencies. Supports matrices of any size with full type annotations and strict error handling.

---

## Table of Contents

- [Installation](#installation)
- [Data Types](#data-types)
- [Functions](#functions)
  - [shape](#shape)
  - [display](#display)
  - [add](#add)
  - [sub](#sub)
  - [mul](#mul)
  - [div](#div)
  - [transpose](#transpose)
  - [determinant](#determinant)
  - [inverse](#inverse)
  - [dot](#dot)
  - [cross](#cross)
  - [minor](#minor)
  - [cofactor](#cofactor)
  - [get_submatrix](#get_submatrix)
- [Error Handling](#error-handling)
- [Examples](#examples)

---

## Installation

No installation required. Just drop `MatOp.py` into your project and import it:

```python
from MatOp import add, mul, inverse, determinant
```

Requires **Python 3.10+** for the built-in `tuple[int, int]` return type syntax.

---

## Data Types

The library uses three type aliases defined at the top of the module:

| Alias    | Equivalent                  | Used For                        |
|----------|-----------------------------|---------------------------------|
| `Number` | `Union[int, float]`         | Scalar values                   |
| `Matrix` | `List[List[Number]]`        | All 2D matrix operations        |
| `Vector` | `List[Number]`              | `dot()` and `cross()` inputs    |

A **Matrix** is represented as a list of rows, where each row is a list of numbers:

```python
A = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
```

---

## Functions

### `shape`
```python
shape(matrix: Matrix) -> tuple[int, int]
```
Returns `(rows, cols)` for a given matrix. Raises `ValueError` if the matrix is empty or has jagged rows (rows of unequal length).

```python
shape([[1, 2], [3, 4]])  # → (2, 2)
shape([[1, 2, 3]])       # → (1, 3)
```

---

### `display`
```python
display(matrix: Matrix) -> None
```
Prints the matrix to stdout with aligned columns. Silently does nothing if `None` is passed.

```python
display([[1, 20, 3], [400, 5, 60]])
#  1  20   3
# 400   5  60
```

---

### `add`
```python
add(matrix_a: Matrix, matrix_b: Matrix) -> Matrix
```
Element-wise addition. Both matrices must have identical dimensions.

```python
add([[1, 2], [3, 4]], [[5, 6], [7, 8]])
# → [[6, 8], [10, 12]]
```

---

### `sub`
```python
sub(matrix_a: Matrix, matrix_b: Matrix) -> Matrix
```
Element-wise subtraction. Both matrices must have identical dimensions.

```python
sub([[5, 6], [7, 8]], [[1, 2], [3, 4]])
# → [[4, 4], [4, 4]]
```

---

### `mul`
```python
mul(matrix_a: Matrix, matrix_b: Matrix) -> Matrix
```
Standard matrix multiplication. The number of columns in `matrix_a` must equal the number of rows in `matrix_b` (inner dimensions must match).

```python
mul([[1, 2], [3, 4]], [[5, 6], [7, 8]])
# → [[19, 22], [43, 50]]
```

---

### `div`
```python
div(matrix_a: Matrix, matrix_b: Matrix) -> Matrix
```
Element-wise division (not standard linear algebra division). Both matrices must have identical dimensions. All values in `matrix_b` must be non-zero. Results are rounded to 2 decimal places.

```python
div([[10, 9], [8, 6]], [[2, 3], [4, 2]])
# → [[5.0, 3.0], [2.0, 3.0]]
```

> **Note:** This is element-wise division, not the same as multiplying by the inverse.

---

### `transpose`
```python
transpose(matrix: Matrix) -> Matrix
```
Returns the transpose of the matrix — rows become columns.

```python
transpose([[1, 2, 3], [4, 5, 6]])
# → [[1, 4], [2, 5], [3, 6]]
```

---

### `determinant`
```python
determinant(matrix: Matrix) -> Number
```
Computes the determinant of a **square** matrix of any size using recursive cofactor expansion. Raises `ValueError` if the matrix is not square.

```python
determinant([[3, 8], [4, 6]])        # → -14
determinant([[2, 3, 1], [4, 0, 2], [1, 5, 3]])  # → -25
```

---

### `inverse`
```python
inverse(matrix: Matrix) -> Matrix
```
Returns the inverse of a **square**, non-singular matrix using the adjugate method. Raises `ValueError` if the matrix is not square or if its determinant is zero (singular matrix).

```python
inverse([[4, 7], [2, 6]])
# → [[0.6, -0.7], [-0.2, 0.4]]
```

---

### `dot`
```python
dot(vector_a: Vector, vector_b: Vector) -> Number
```
Computes the dot product of two **1D vectors** of equal length. Raises `TypeError` if 2D matrices are passed, and `ValueError` if the vectors differ in length.

```python
dot([1, 2, 3], [4, 5, 6])  # → 32
```

---

### `cross`
```python
cross(vector_a: Vector, vector_b: Vector) -> Vector
```
Computes the cross product of two **3D vectors**. Returns a 3-element vector perpendicular to both inputs. Raises `ValueError` if either input is not length 3.

```python
cross([1, 0, 0], [0, 1, 0])  # → [0, 0, 1]
```

---

### `minor`
```python
minor(matrix: Matrix, i: int, j: int) -> Number
```
Returns the minor of element at row `i`, column `j` — the determinant of the matrix with row `i` and column `j` removed.

---

### `cofactor`
```python
cofactor(matrix: Matrix, i: int, j: int) -> Number
```
Returns the cofactor of element at row `i`, column `j` — the signed minor: `(-1)^(i+j) * minor(matrix, i, j)`.

---

### `get_submatrix`
```python
get_submatrix(matrix: Matrix, i: int, j: int) -> Matrix
```
Returns a new matrix with row `i` and column `j` removed. Used internally by `minor()` and `determinant()`.

---

## Error Handling

All functions raise exceptions rather than printing errors and returning `None`. This allows callers to handle failures gracefully:

```python
try:
    result = inverse([[1, 2], [2, 4]])  # singular matrix
except ValueError as e:
    print(f"Could not invert: {e}")
```

| Exception          | Raised When                                              |
|--------------------|----------------------------------------------------------|
| `ValueError`       | Shape mismatch, non-square matrix, singular matrix, etc. |
| `TypeError`        | Wrong input type (e.g. 2D matrix passed to `dot()`)      |
| `ZeroDivisionError`| A zero element is found in `matrix_b` during `div()`     |

---

## Examples

```python
from MatOp import add, mul, determinant, inverse, dot, cross, transpose, display

A = [[1, 2], [3, 4]]
B = [[5, 6], [7, 8]]

display(add(A, B))
# 6   8
# 10  12

display(mul(A, B))
# 19  22
# 43  50

print(determinant(A))   # → -2

display(inverse(A))
# -2.0   1.0
#  1.5  -0.5

print(dot([1, 2, 3], [4, 5, 6]))        # → 32
print(cross([1, 0, 0], [0, 1, 0]))      # → [0, 0, 1]
display(transpose([[1, 2, 3], [4, 5, 6]]))
# 1  4
# 2  5
# 3  6
```