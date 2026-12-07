from typing import List
from scraper.models import AirfareRecord


def standardise_airfare_record(record: AirfareRecord) -> AirfareRecord:
    return record.model_copy(
        update={
            "airline": record.airline.strip(),
            "source": record.source.strip(),
            "origin": record.origin.strip().upper(),
            "destination": record.destination.strip().upper(),
            "currency": record.currency.strip().upper()
        }
    )


def clean_airfare_records(
    records: List[AirfareRecord]
) -> List[AirfareRecord]:

    cleaned_records = []
    seen = set()

    for record in records:

        if record.price <= 0:
            continue
        if not all([
            record.airline.strip(),
            record.source.strip(),
            record.origin.strip(),
            record.destination.strip(),
            record.departure_date.strip()
        ]):
            continue
        record = standardise_airfare_record(record)
        # Validate currency
        if record.currency != "INR":
            continue

        key = (
            record.airline,
            record.source,
            record.origin,
            record.destination,
            record.departure_date,
            record.price
        )

        if key in seen:
            continue

        seen.add(key)
        cleaned_records.append(record)

    return cleaned_records