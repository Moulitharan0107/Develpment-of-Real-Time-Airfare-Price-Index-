"""Base interface for authorised airfare data sources.

Implement a source adapter only after confirming the source permits automated access.
"""
from abc import ABC, abstractmethod
from typing import Any

class FareSource(ABC):
    @abstractmethod
    def fetch_fares(self, origin: str, destination: str, departure_date: str) -> list[dict[str, Any]]:
        """Return normalised fare observations from an authorised source."""
        raise NotImplementedError
