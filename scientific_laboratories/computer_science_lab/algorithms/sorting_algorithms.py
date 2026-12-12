"""ATLAS CS Lab - Sorting Algorithms (v6.2.0)."""
from typing import List
VERSION = "6.2.0"

class Sorter:
    @staticmethod
    def bubble_sort(arr: List[int]) -> List[int]:
        n = len(arr)
        for i in range(n):
            for j in range(0, n - i - 1):
                if arr[j] > arr[j + 1]:
                    arr[j], arr[j + 1] = arr[j + 1], arr[j]
        return arr

    @staticmethod
    def quick_sort(arr: List[int]) -> List[int]:
        if len(arr) <= 1:
            return arr
        pivot = arr[len(arr) // 2]
        left = [x for x in arr if x < pivot]
        middle = [x for x in arr if x == pivot]
        right = [x for x in arr if x > pivot]
        return Sorter.quick_sort(left) + middle + Sorter.quick_sort(right)

def self_test() -> bool:
    data = [5, 2, 9, 1, 5, 6]
    assert Sorter.bubble_sort(data.copy()) == [1, 2, 5, 5, 6, 9]
    assert Sorter.quick_sort(data.copy()) == [1, 2, 5, 5, 6, 9]
    print("sorting_algorithms: OK")
    return True

if __name__ == "__main__": self_test()
