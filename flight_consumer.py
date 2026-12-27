
import os
import json
import psycopg2

from dotenv import load_dotenv
from kafka import KafkaConsumer
from psycopg2.extras import Json

load_dotenv()

# Connect to PostgreSQL
db = psycopg2.connect(
    host=os.getenv("DB_HOST"),
    port=os.getenv("DB_PORT"),
    database=os.getenv("DB_NAME"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD")
)

cursor = db.cursor()

# Connect to Kafka
consumer = KafkaConsumer(
    "flight_data",
    bootstrap_servers=["localhost:9092"],
    group_id="flight-db-consumer",
    auto_offset_reset="earliest",
    value_deserializer=lambda x: json.loads(x.decode("utf-8"))
)

def to_number(value):
    try:
        return float(value) if value is not None else None
    except (ValueError, TypeError):
        return None

print("Flight consumer started. Waiting for messages...")

try:
    for record in consumer:
        message = record.value
        flight = message.get("flight")

        # Ignore earlier test messages
        if not flight:
            continue

        airline = flight.get("airline") or {}
        flight_info = flight.get("flight") or {}
        departure = flight.get("departure") or {}
        arrival = flight.get("arrival") or {}

        query = """
        INSERT INTO flight_movements (
            flight_number,
            airline,
            flight_date,
            flight_status,
            flight_type,
            departure_airport,
            departure_iata,
            departure_scheduled,
            departure_actual,
            departure_delay_min,
            arrival_airport,
            arrival_iata,
            arrival_scheduled,
            arrival_actual,
            arrival_delay_min,
            raw_payload
        )
        VALUES (
            %s, %s, %s, %s, %s, %s, %s, %s,
            %s, %s, %s, %s, %s, %s, %s, %s
        )
        """

        values = (
            flight_info.get("iata"),
            airline.get("name"),
            flight.get("flight_date"),
            flight.get("flight_status"),
            message.get("movement_type"),
            departure.get("airport"),
            departure.get("iata"),
            departure.get("scheduled"),
            departure.get("actual"),
            to_number(departure.get("delay")),
            arrival.get("airport"),
            arrival.get("iata"),
            arrival.get("scheduled"),
            arrival.get("actual"),
            to_number(arrival.get("delay")),
            Json(message)
        )

        try:
            cursor.execute(query, values)
            db.commit()

            print(
                "Saved flight:",
                flight_info.get("iata"),
                "| Status:",
                flight.get("flight_status")
            )

        except Exception as error:
            db.rollback()
            print("Database insertion error:", error)

except KeyboardInterrupt:
    print("\nFlight consumer stopped.")

finally:
    consumer.close()
    cursor.close()
    db.close()
