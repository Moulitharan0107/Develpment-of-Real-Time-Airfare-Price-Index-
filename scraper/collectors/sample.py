from typing import List
from datetime import datetime
from scraper.collectors.base import BaseCollector
from scraper.models import AirfareRecord


class SampleCollector(BaseCollector):

    def __init__(self):
        super().__init__("Sample")

    async def collect(
        self,
        origin: str,
        destination: str,
        departure_date: str
    ) -> List[AirfareRecord]:

        return [
            AirfareRecord(
                airline="IndiGo",
                source=self.source_name,
                origin=origin,
                destination=destination,
                departure_date=departure_date,
                price=5500,
                collected_at=datetime.now().isoformat(),
                stops=0
            )
        ]