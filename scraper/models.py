from pydantic import BaseModel, Field

class AirfareRecord(BaseModel):
    airline: str
    source: str
    origin: str
    destination: str
    departure_date: str
    price: float = Field(gt=0)
    currency: str = "INR"
    collected_at: str
    stops: int = 0