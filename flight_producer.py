
import os
import requests
import json
from datetime import datetime, timezone
from dotenv import load_dotenv
from kafka import KafkaProducer

load_dotenv()

API_KEY = os.getenv("FLIGHT_API_KEY")

if not API_KEY:
    raise ValueError("Flight API key not found in .env")

# Connect to Kafka
producer = KafkaProducer(
    bootstrap_servers=["localhost:9092"],
    value_serializer=lambda value: json.dumps(value).encode("utf-8")
)

url = "https://api.aviationstack.com/v1/flights"

# Fetch both departures and arrivals
flight_requests = [
    ("DEPARTURE", {"dep_iata": "BLR"}),
    ("ARRIVAL", {"arr_iata": "BLR"})
]

try:
    total_sent = 0

    for movement_type, filters in flight_requests:

        params = {
            "access_key": API_KEY,
            "limit": 100,
            **filters
        }

        print(f"\nFetching {movement_type} flights...")

        try:
            response = requests.get(
                url,
                params=params,
                timeout=30
            )

            response.raise_for_status()
            result = response.json()

            if "error" in result:
                print(f"API error for {movement_type}: {result['error']}")
                continue

            flights = result.get("data", [])

            if not flights:
                print(f"No {movement_type.lower()} records received.")
                continue

            for flight in flights:
                message = {
                    "airport_iata": "BLR",
                    "movement_type": movement_type,
                    "collected_at": datetime.now(timezone.utc).isoformat(),
                    "flight": flight
                }

                producer.send("flight_data", message)

            producer.flush()

            print(f"{movement_type} records sent:", len(flights))
            total_sent += len(flights)

        except Exception as error:
            print(f"Error fetching {movement_type} flights: {error}")

    print("\nFlight data collection completed.")
    print("Airport: Bengaluru (BLR)")
    print("Total records sent:", total_sent)
    print("Kafka topic: flight_data")

finally:
    producer.close()
