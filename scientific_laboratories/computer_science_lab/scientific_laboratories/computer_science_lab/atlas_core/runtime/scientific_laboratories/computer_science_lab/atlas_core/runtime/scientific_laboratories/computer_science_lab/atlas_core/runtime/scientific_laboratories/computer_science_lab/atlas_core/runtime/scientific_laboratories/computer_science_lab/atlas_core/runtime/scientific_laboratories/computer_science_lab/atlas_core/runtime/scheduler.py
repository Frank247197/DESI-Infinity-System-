
"""Managed background task scheduling."""

from concurrent.futures import ThreadPoolExecutor
from threading import RLock


class TaskScheduler:
    def __init__(self, workers=4):
        if not isinstance(workers, int) or workers < 1:
            raise ValueError("workers must be a positive integer.")

        self._executor = ThreadPoolExecutor(
            max_workers=workers,
            thread_name_prefix="atlas-runtime"
        )
        self._futures = set()
        self._lock = RLock()
        self._closed = False

    def submit(self, function, *args, **kwargs):
        with self._lock:
            if self._closed:
                raise RuntimeError("Scheduler is closed.")

            future = self._executor.submit(function, *args, **kwargs)
            self._futures.add(future)
            future.add_done_callback(self._discard)
            return future

    def _discard(self, future):
        with self._lock:
            self._futures.discard(future)

    def shutdown(self, wait=True, cancel_pending=False):
        with self._lock:
            if self._closed:
                return
            self._closed = True

        self._executor.shutdown(
            wait=wait,
            cancel_futures=cancel_pending
        )
