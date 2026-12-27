
-- 1. Individual flight details
CREATE OR REPLACE VIEW flight_dashboard_view AS
SELECT
    id,
    flight_number,
    airline,
    flight_date,
    flight_status,
    flight_type AS movement_type,
    departure_airport,
    departure_iata,
    arrival_airport,
    arrival_iata,
    departure_scheduled,
    arrival_scheduled,
    COALESCE(departure_scheduled, arrival_scheduled)
        AT TIME ZONE 'Asia/Kolkata' AS scheduled_time_ist,
    COALESCE(departure_delay_min, arrival_delay_min) AS delay_minutes
FROM flight_movements;

-- 2. Hourly airport traffic
CREATE OR REPLACE VIEW hourly_traffic_view AS
SELECT
    DATE_TRUNC('hour', scheduled_time_ist) AS hour_ist,
    COUNT(*) FILTER (
        WHERE UPPER(movement_type) = 'ARRIVAL'
    ) AS total_arrivals,
    COUNT(*) FILTER (
        WHERE UPPER(movement_type) = 'DEPARTURE'
    ) AS total_departures,
    COUNT(*) AS total_movements
FROM flight_dashboard_view
WHERE scheduled_time_ist IS NOT NULL
GROUP BY DATE_TRUNC('hour', scheduled_time_ist);

-- 3. Airport KPI summary
CREATE OR REPLACE VIEW airport_kpi_view AS
SELECT
    COUNT(*) AS total_flight_records,
    COUNT(*) FILTER (
        WHERE UPPER(flight_type) = 'ARRIVAL'
    ) AS total_arrivals,
    COUNT(*) FILTER (
        WHERE UPPER(flight_type) = 'DEPARTURE'
    ) AS total_departures,
    COUNT(*) FILTER (
        WHERE LOWER(flight_status) IN ('cancelled', 'canceled')
    ) AS cancelled_flights,
    COUNT(*) FILTER (
        WHERE COALESCE(departure_delay_min, arrival_delay_min) > 0
    ) AS delayed_flights,
    ROUND(
        AVG(COALESCE(departure_delay_min, arrival_delay_min)), 2
    ) AS average_delay_minutes
FROM flight_movements;

-- 4. Latest weather reading
CREATE OR REPLACE VIEW latest_weather_view AS
SELECT DISTINCT ON (airport_iata)
    airport_iata,
    temperature_c,
    humidity_percent,
    wind_speed_kmh,
    precipitation_mm,
    collected_at
FROM weather_data
ORDER BY airport_iata, collected_at DESC;