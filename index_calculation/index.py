"""Airfare index calculations.

The official/approved index methodology, route weights and base period must be
specified before implementing a production index.
"""

def price_relative(current_price: float, base_price: float) -> float:
    if base_price <= 0:
        raise ValueError("base_price must be greater than zero")
    return (current_price / base_price) * 100
