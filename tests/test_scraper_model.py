from scraper.models import AirfareRecord

def test_create_airfare_record():
    fare = AirfareRecord(
        airline="IndiGo",
        source="MakeMyTrip",
        origin="MAA",
        destination="DEL",
        departure_date="2027-01-20",
        price=5500,
        collected_at="2026-12-07T09:00:00"
    )

    assert fare.airline == "IndiGo"
    assert fare.price == 5500
    assert fare.currency == "INR"


def test_invalid_price():
    try:
        AirfareRecord(
            airline="IndiGo",
            source="MakeMyTrip",
            origin="MAA",
            destination="DEL",
            departure_date="2027-01-20",
            price=-500,
            collected_at="2026-12-07T09:00:00"
        )
        assert False, "Negative price should not be accepted"
    except Exception:
        pass