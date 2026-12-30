"""Validated numerical computing utilities."""

import math


class ScientificComputeEngine:

    @staticmethod
    def dot_product(a, b):
        if len(a) != len(b):
            raise ValueError("Vector dimensions must match.")

        return sum(x * y for x, y in zip(a, b))

    @staticmethod
    def vector_norm(vector):
        return math.sqrt(sum(x * x for x in vector))

    @staticmethod
    def matrix_multiply(a, b):
        if not a or not b:
            raise ValueError("Matrices cannot be empty.")

        if any(len(row) != len(a[0]) for row in a):
            raise ValueError("Matrix A has inconsistent dimensions.")

        if any(len(row) != len(b[0]) for row in b):
            raise ValueError("Matrix B has inconsistent dimensions.")

        if len(a[0]) != len(b):
            raise ValueError("Matrix dimensions are incompatible.")

        return [
            [
                sum(a[i][k] * b[k][j] for k in range(len(b)))
                for j in range(len(b[0]))
            ]
            for i in range(len(a))
        ]

    @staticmethod
    def solve_linear_2x2(matrix, vector):
        if len(matrix) != 2 or any(len(row) != 2 for row in matrix):
            raise ValueError("A 2x2 matrix is required.")

        if len(vector) != 2:
            raise ValueError("A two-element vector is required.")

        a, b = matrix[0]
        c, d = matrix[1]
        e, f = vector

        determinant = a * d - b * c

        if math.isclose(determinant, 0.0, abs_tol=1e-12):
            raise ValueError("System has no unique solution.")

        return [
            (e * d - b * f) / determinant,
            (a * f - e * c) / determinant,
        ]

    @staticmethod
    def statistics(values):
        if not values:
            raise ValueError("Dataset cannot be empty.")

        if any(not math.isfinite(float(x)) for x in values):
            raise ValueError("Dataset contains invalid numbers.")

        ordered = sorted(values)
        count = len(ordered)
        average = sum(ordered) / count

        return {
            "count": count,
            "mean": average,
            "minimum": ordered[0],
            "maximum": ordered[-1],
            "median": (
                ordered[count // 2]
                if count % 2
                else (ordered[count // 2 - 1] + ordered[count // 2]) / 2
            ),
        }

    def health_check(self):
        return self.dot_product([1, 2], [3, 4]) == 11
