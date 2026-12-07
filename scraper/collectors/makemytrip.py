
from typing import List

from scraper.collectors.base import BaseCollector
from scraper.models import AirfareRecord


class MakeMyTripCollector(BaseCollector):

    def __init__(self):
        super().__init__("MakeMyTrip")

    async def collect(
        self,
        origin: str,
        destination: str,
        departure_date: str
    ) -> List[AirfareRecord]:

        # Website scraping logic will be added next.
        return []
