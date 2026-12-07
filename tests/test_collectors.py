import asyncio

from scraper.collectors import (
    MakeMyTripCollector,
    SkyscannerCollector,
    SampleCollector
)


def test_makemytrip_collector():
    collector = MakeMyTripCollector()
    assert collector.source_name == "MakeMyTrip"


def test_skyscanner_collector():
    collector = SkyscannerCollector()
    assert collector.source_name == "Skyscanner"


def test_collector_returns_list():
    collector = MakeMyTripCollector()

    result = asyncio.run(
        collector.collect("MAA", "DEL", "2027-01-20")
    )

    assert isinstance(result, list)
    assert result == []


def test_sample_collector():
    collector = SampleCollector()
    assert collector.source_name == "Sample"


def test_sample_collector_returns_fare():
    collector = SampleCollector()

    result = asyncio.run(
        collector.collect("MAA", "DEL", "2027-01-20")
    )

    assert len(result) == 1
    assert result[0].airline == "IndiGo"
    assert result[0].price == 5500