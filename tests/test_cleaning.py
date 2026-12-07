from scraper.models import AirfareRecord

from data_processing.cleaning import (
    clean_airfare_records,
    standardise_airfare_record
)


def create_record(price):
    return AirfareRecord(
        airline="IndiGo",
        source="Sample",
        origin="MAA",
        destination="DEL",
        departure_date="2027-01-20",
        price=price,
        collected_at="2026-12-07T10:00:00"
    )


def test_remove_duplicate_records():
    records = [
        create_record(5500),
        create_record(5500),
        create_record(6000)
    ]

    result = clean_airfare_records(records)

    assert len(result) == 2


def test_keep_valid_records():
    records = [create_record(5500)]

    result = clean_airfare_records(records)

    assert len(result) == 1
    assert result[0].price == 5500


def test_standardise_airfare_record():
    record = create_record(5500).model_copy(
        update={
            "origin": " maa ",
            "destination": " del ",
            "currency": "inr"
        }
    )

    result = standardise_airfare_record(record)

    assert result.origin == "MAA"
    assert result.destination == "DEL"
    assert result.currency == "INR"
def test_remove_records_with_missing_fields():
    record = create_record(5500).model_copy(
        update={"airline": " "}
    )

    result = clean_airfare_records([record])

    assert len(result) == 0
def test_remove_non_inr_records():
    record = create_record(5500).model_copy(
        update={"currency": "USD"}
    )

    result = clean_airfare_records([record])

    assert len(result) == 0