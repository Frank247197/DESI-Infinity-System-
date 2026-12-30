"""Performance measurement for laboratory components."""

import time
from statistics import mean


def benchmark(function, *args, repetitions=5, **kwargs):
    if not callable(function):
        raise TypeError("A callable function is required.")

    if repetitions < 1 or repetitions > 1000:
        raise ValueError("Repetitions must be between 1 and 1000.")

    durations = []
    result = None

    for _ in range(repetitions):
        start = time.perf_counter()
        result = function(*args, **kwargs)
        durations.append(time.perf_counter() - start)

    return {
        "function": getattr(function, "__name__", "unknown"),
        "repetitions": repetitions,
        "mean_seconds": mean(durations),
        "minimum_seconds": min(durations),
        "maximum_seconds": max(durations),
        "last_result": result,
    }
