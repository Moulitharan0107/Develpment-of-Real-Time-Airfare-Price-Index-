
from typing import List

from scraper.collectors.base import BaseCollector
from scraper.models import AirfareRecord


class SkyscannerCollector(BaseCollector):

    def __init__(self):
        super().__init__("Skyscanner")

    async def collect(
        self,
        origin: str,
        destination: str,
        departure_date: str
    ) -> List[AirfareRecord]:

        # Live Skyscanner integration will be added later.
        return []
