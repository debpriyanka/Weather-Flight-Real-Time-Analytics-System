
CREATE TABLE IF NOT EXISTS flight_movements (
    id BIGSERIAL PRIMARY KEY,
    flight_number VARCHAR(30),
    airline VARCHAR(100),
    flight_date DATE,
    flight_status VARCHAR(30),
    flight_type VARCHAR(20),
    departure_airport VARCHAR(150),
    departure_iata VARCHAR(10),
    departure_scheduled TIMESTAMPTZ,
    departure_actual TIMESTAMPTZ,
    departure_delay_min NUMERIC,
    arrival_airport VARCHAR(150),
    arrival_iata VARCHAR(10),
    arrival_scheduled TIMESTAMPTZ,
    arrival_actual TIMESTAMPTZ,
    arrival_delay_min NUMERIC,
    collected_at TIMESTAMPTZ DEFAULT CURRENT_TIMESTAMP,
    raw_payload JSONB
);

CREATE TABLE IF NOT EXISTS flight_schedules (
    id BIGSERIAL PRIMARY KEY,
    flight_number VARCHAR(30),
    airline VARCHAR(100),
    flight_date DATE,
    flight_type VARCHAR(20),
    airport_iata VARCHAR(10),
    scheduled_time TIMESTAMPTZ,
    estimated_time TIMESTAMPTZ,
    actual_time TIMESTAMPTZ,
    flight_status VARCHAR(30),
    collected_at TIMESTAMPTZ DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS weather_data (
    id BIGSERIAL PRIMARY KEY,
    airport_iata VARCHAR(10),
    temperature_c NUMERIC,
    humidity_percent NUMERIC,
    wind_speed_kmh NUMERIC,
    precipitation_mm NUMERIC,
    weather_code INTEGER,
    collected_at TIMESTAMPTZ DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS airport_metrics (
    id BIGSERIAL PRIMARY KEY,
    airport_iata VARCHAR(10),
    metric_timestamp TIMESTAMPTZ DEFAULT CURRENT_TIMESTAMP,
    total_arrivals INTEGER DEFAULT 0,
    total_departures INTEGER DEFAULT 0,
    total_movements INTEGER DEFAULT 0,
    delayed_flights INTEGER DEFAULT 0,
    cancelled_flights INTEGER DEFAULT 0,
    average_delay_min NUMERIC
);
