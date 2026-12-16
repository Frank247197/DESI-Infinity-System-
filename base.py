from abc import ABC, abstractmethod
from .types import DiscoveryQuery
from ..models import ResourceCandidate

class DiscoveryProvider(ABC):
    name = "abstract"
    @abstractmethod
    def search(self, query: DiscoveryQuery) -> list[ResourceCandidate]:
        """Return metadata candidates only; never silently download content."""
        raise NotImplementedError
