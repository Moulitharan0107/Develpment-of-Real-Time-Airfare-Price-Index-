-- Initial conceptual schema. Review and extend before production use.
CREATE TABLE IF NOT EXISTS fare_observations (
    id BIGSERIAL PRIMARY KEY,
    source_name TEXT NOT NULL,
    airline_name TEXT,
    origin CHAR(3) NOT NULL,
    destination CHAR(3) NOT NULL,
    departure_date DATE NOT NULL,
    observed_at TIMESTAMPTZ NOT NULL,
    total_price NUMERIC(12, 2) NOT NULL CHECK (total_price >= 0),
    currency CHAR(3) NOT NULL DEFAULT 'INR',
    booking_window_days INTEGER,
    source_reference TEXT
);
