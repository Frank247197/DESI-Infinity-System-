
"""Native ATLAS module registry."""

from threading import RLock
from .contracts import ModuleDescriptor
from .errors import RegistrationError, ModuleNotFoundError


class ModuleRegistry:
    def __init__(self):
        self._modules = {}
        self._lock = RLock()

    def register(self, descriptor):
        if not isinstance(descriptor, ModuleDescriptor):
            raise RegistrationError("Invalid module descriptor")

        with self._lock:
            if descriptor.module_id in self._modules:
                raise RegistrationError(
                    f"Module already registered: {descriptor.module_id}"
                )
            self._modules[descriptor.module_id] = descriptor

        return descriptor.module_id

    def get(self, module_id):
        with self._lock:
            if module_id not in self._modules:
                raise ModuleNotFoundError(module_id)
            return self._modules[module_id]

    def list_modules(self):
        with self._lock:
            return tuple(self._modules.values())

    def contains(self, module_id):
        with self._lock:
            return module_id in self._modules

    def count(self):
        with self._lock:
            return len(self._modules)


def self_test():
    from .contracts import ModuleDescriptor

    registry = ModuleRegistry()
    item = ModuleDescriptor(
        "test.engine", "Test Engine", "1.0",
        "Registry test", "testing"
    )
    registry.register(item)
    assert registry.contains("test.engine")
    assert registry.count() == 1
    print("registry: OK")
    return True


if __name__ == "__main__":
    self_test()
