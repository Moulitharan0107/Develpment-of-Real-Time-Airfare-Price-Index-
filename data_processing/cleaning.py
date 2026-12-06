"""Data validation and cleaning functions will be implemented here."""

def validate_fare_record(record: dict) -> bool:
    """Basic structural validation; expand with project-specific rules."""
    required = ("origin", "destination", "departure_date", "total_price", "currency")
    return all(record.get(field) not in (None, "") for field in required)
