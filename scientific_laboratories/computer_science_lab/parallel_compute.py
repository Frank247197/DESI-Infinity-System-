"""Parallel numerical workloads using isolated process workers."""

from concurrent.futures import ProcessPoolExecutor


def _square_chunk(values):
    return [value * value for value in values]


class ParallelCompute:

    @staticmethod
    def split(values, chunks):
        if chunks < 1:
            raise ValueError("Chunk count must be positive.")

        if not values:
            return []

        size = (len(values) + chunks - 1) // chunks

        return [
            values[index:index + size]
            for index in range(0, len(values), size)
        ]

    @staticmethod
    def square(values, workers=2):
        if workers < 1:
            raise ValueError("Worker count must be positive.")

        chunks = ParallelCompute.split(values, workers)

        if not chunks:
            return []

        with ProcessPoolExecutor(max_workers=workers) as executor:
            results = list(executor.map(_square_chunk, chunks))

        return [
            value
            for chunk in results
            for value in chunk
        ]

    def health_check(self):
        return self.square([2, 3], workers=1) == [4, 9]
