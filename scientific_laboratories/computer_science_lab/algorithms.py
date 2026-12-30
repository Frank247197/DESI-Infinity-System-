"""ATLAS scientific computing algorithms."""


def bubble_sort(values):
    result = list(values)

    for i in range(len(result)):
        for j in range(len(result) - i - 1):
            if result[j] > result[j + 1]:
                result[j], result[j + 1] = (
                    result[j + 1],
                    result[j],
                )

    return result


def binary_search(values, target):
    low, high = 0, len(values) - 1

    while low <= high:
        middle = (low + high) // 2

        if values[middle] == target:
            return middle

        if values[middle] < target:
            low = middle + 1
        else:
            high = middle - 1

    return -1


def mean(values):
    if not values:
        raise ValueError("Cannot calculate mean of empty data.")

    return sum(values) / len(values)


def standard_deviation(values):
    if len(values) < 2:
        raise ValueError("At least two values are required.")

    average = mean(values)
    variance = sum((x - average) ** 2 for x in values) / len(values)

    return variance ** 0.5
