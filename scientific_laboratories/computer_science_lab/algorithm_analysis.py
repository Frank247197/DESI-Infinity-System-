"""Algorithm complexity and performance analysis."""

import time


class AlgorithmAnalyzer:

    @staticmethod
    def classify_complexity(name):
        classes = {
            "constant": "O(1)",
            "logarithmic": "O(log n)",
            "linear": "O(n)",
            "linearithmic": "O(n log n)",
            "quadratic": "O(n^2)",
            "cubic": "O(n^3)",
            "exponential": "O(2^n)",
        }

        if name not in classes:
            raise ValueError("Unknown complexity category.")

        return classes[name]

    @staticmethod
    def measure(function, *args, repetitions=5):
        if not callable(function):
            raise TypeError("A callable is required.")

        if not 1 <= repetitions <= 1000:
            raise ValueError("Invalid repetition count.")

        durations = []
        result = None

        for _ in range(repetitions):
            start = time.perf_counter()
            result = function(*args)
            durations.append(time.perf_counter() - start)

        return {
            "function": getattr(function, "__name__", "unknown"),
            "repetitions": repetitions,
            "average_seconds": sum(durations) / len(durations),
            "fastest_seconds": min(durations),
            "slowest_seconds": max(durations),
            "result": result,
        }

    @staticmethod
    def compare(functions, data):
        report = {}

        for name, function in functions.items():
            report[name] = AlgorithmAnalyzer.measure(
                function, data
            )

        return report

    def health_check(self):
        return self.classify_complexity("linear") == "O(n)"
