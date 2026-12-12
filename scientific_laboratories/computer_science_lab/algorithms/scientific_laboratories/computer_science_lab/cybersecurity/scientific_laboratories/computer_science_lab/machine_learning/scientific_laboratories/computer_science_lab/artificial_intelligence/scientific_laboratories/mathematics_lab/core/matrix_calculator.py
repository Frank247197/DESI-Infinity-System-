"""ATLAS Math Lab - Matrix Calculator (v6.2.0)."""
from typing import List
VERSION = "6.2.0"

class MatrixCalculator:
    @staticmethod
    def multiply(matrix_a: List[List[float]], matrix_b: List[List[float]]) -> List[List[float]]:
        if len(matrix_a[0]) != len(matrix_b):
            raise ValueError("Matrix dimensions do not align for multiplication.")
            
        result = [[0.0 for _ in range(len(matrix_b[0]))] for _ in range(len(matrix_a))]
        for i in range(len(matrix_a)):
            for j in range(len(matrix_b[0])):
                for k in range(len(matrix_b)):
                    result[i][j] += matrix_a[i][k] * matrix_b[k][j]
        return result

def self_test() -> bool:
    A = [[1.0, 2.0], [3.0, 4.0]]
    B = [[2.0, 0.0], [1.0, 2.0]]
    assert MatrixCalculator.multiply(A, B) == [[4.0, 4.0], [10.0, 8.0]]
    print("matrix_calculator: OK")
    return True

if __name__ == "__main__": self_test()
