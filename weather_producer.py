
import requests
import json
from datetime import datetime, timezone
from kafka import KafkaProducer

# Bengaluru Airport coordinates
LATITUDE = 13.1986
LONGITUDE = 77.7066

# Connect to Kafka
producer = KafkaProducer(
    bootstrap_servers=["localhost:9092"],
    value_serializer=lambda value: json.dumps(value).encode("utf-8")
)

url = "https://api.open-meteo.com/v1/forecast"

params = {
    "latitude": LATITUDE,
    "longitude": LONGITUDE,
    "current": (
        "temperature_2m,"
        "relative_humidity_2m,"
        "precipitation,"
        "wind_speed_10m"
    ),
    "timezone": "Asia/Kolkata"
}

try:
    response = requests.get(url, params=params, timeout=30)
    response.raise_for_status()

    data = response.json()
    current = data["current"]

    weather_message = {
        "airport_iata": "BLR",
        "temperature_c": current["temperature_2m"],
        "humidity_percent": current["relative_humidity_2m"],
        "wind_speed_kmh": current["wind_speed_10m"],
        "precipitation_mm": current["precipitation"],
        "observation_time": current["time"],
        "collected_at": datetime.now(timezone.utc).isoformat()
    }

    producer.send("weather_data", weather_message)
    producer.flush()

    print("Weather data sent successfully!")
    print("Temperature:", weather_message["temperature_c"], "°C")
    print("Humidity:", weather_message["humidity_percent"], "%")
    print("Wind Speed:", weather_message["wind_speed_kmh"], "km/h")
    print("Kafka topic: weather_data")

except Exception as error:
    print("Error:", error)

finally:
    producer.close()
