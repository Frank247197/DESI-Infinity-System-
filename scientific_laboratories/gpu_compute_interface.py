
"""Backend-neutral compute interface with safe CPU fallback."""

import math


class GPUComputeInterface:
    def __init__(self):
        self.backend = "CPU"
        self._gpu = None

        try:
            import cupy
            if cupy.cuda.runtime.getDeviceCount() > 0:
                self._gpu = cupy
                self.backend = "CUPY"
        except (ImportError, RuntimeError, OSError):
            self._gpu = None

    @staticmethod
    def _validate(values):
        if not isinstance(values, (list, tuple)):
            raise ValueError("Input must be a list or tuple.")

        result = []
        for value in values:
            if isinstance(value, bool) or not isinstance(value, (int, float)):
                raise ValueError("Values must be numeric.")
            if not math.isfinite(value):
                raise ValueError("Values must be finite.")
            result.append(float(value))

        return result

    def square(self, values):
        values = self._validate(values)

        if self._gpu is not None:
            try:
                array = self._gpu.asarray(values)
                return self._gpu.asnumpy(array ** 2).tolist()
            except Exception:
                # Preserve availability through a CPU fallback.
                self._gpu = None
                self.backend = "CPU_FALLBACK"

        return [value * value for value in values]

    def get_backend(self):
        return self.backend
