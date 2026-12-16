"""Provider registry. Network adapters can be added behind explicit opt-in."""
from .base import DiscoveryProvider

class ProviderHub:
    def __init__(self):
        self._providers = {}
    def register(self, provider: DiscoveryProvider):
        if provider.name in self._providers:
            raise ValueError(f"Provider already registered: {provider.name}")
        self._providers[provider.name] = provider
    def get(self, name: str) -> DiscoveryProvider:
        return self._providers[name]
    def names(self) -> list[str]:
        return sorted(self._providers)
