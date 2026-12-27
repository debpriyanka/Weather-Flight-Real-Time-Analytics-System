
from kafka import KafkaProducer
import json

producer = KafkaProducer(
    bootstrap_servers=["localhost:9092"],
    value_serializer=lambda value: json.dumps(value).encode("utf-8")
)

# Send a test flight message
flight_message = {
    "flight_number": "TEST101",
    "airport": "BLR",
    "flight_status": "scheduled"
}

producer.send("flight_data", flight_message)

# Send a test weather message
weather_message = {
    "airport": "BLR",
    "temperature": 27.9,
    "humidity": 52
}

producer.send("weather_data", weather_message)

producer.flush()
producer.close()

print("Successfully sent test messages to both Kafka topics!")
