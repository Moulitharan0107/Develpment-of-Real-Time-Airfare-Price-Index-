
from abc import ABC, abstractmethod
from typing import List

from scraper.models import AirfareRecord


class BaseCollector(ABC):
    """Base class for all airfare website collectors."""

    def __init__(self, source_name: str):
        self.source_name = source_name

    @abstractmethod
    async def collect(
        self,
        origin: str,
        destination: str,
        departure_date: str
    ) -> List[AirfareRecord]:
        """Collect airfare records from a travel website."""
        pass
