"""Bounded task scheduling for trusted computational functions."""

from concurrent.futures import ThreadPoolExecutor, as_completed
from threading import BoundedSemaphore


class TaskScheduler:

    def __init__(self, workers=4, maximum_pending=100):
        if workers < 1 or maximum_pending < workers:
            raise ValueError("Invalid scheduler limits.")

        self.executor = ThreadPoolExecutor(max_workers=workers)
        self.capacity = BoundedSemaphore(maximum_pending)
        self.closed = False

    def submit(self, function, *args, **kwargs):
        if self.closed:
            raise RuntimeError("Scheduler is closed.")

        if not callable(function):
            raise TypeError("A callable function is required.")

        if not self.capacity.acquire(blocking=False):
            raise RuntimeError("Task capacity reached.")

        try:
            future = self.executor.submit(
                function, *args, **kwargs
            )
        except Exception:
            self.capacity.release()
            raise

        future.add_done_callback(
            lambda completed: self.capacity.release()
        )

        return future

    @staticmethod
    def collect(futures):
        results = []

        for future in as_completed(futures):
            results.append(future.result())

        return results

    def shutdown(self, wait=True):
        self.closed = True
        self.executor.shutdown(wait=wait)

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        self.shutdown()

    def health_check(self):
        return not self.closed
