
import os
import json
import psycopg2

from dotenv import load_dotenv
from kafka import KafkaConsumer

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
    "weather_data",
    bootstrap_servers=["localhost:9092"],
    group_id="weather-db-consumer",
    auto_offset_reset="earliest",
    value_deserializer=lambda x: json.loads(x.decode("utf-8"))
)

print("Weather consumer started. Waiting for messages...")

try:
    for record in consumer:
        weather = record.value

        # Ignore earlier test messages
        if "temperature_c" not in weather:
            continue

        query = """
        INSERT INTO weather_data (
            airport_iata,
            temperature_c,
            humidity_percent,
            wind_speed_kmh,
            precipitation_mm,
            collected_at
        )
        VALUES (%s, %s, %s, %s, %s, %s)
        """

        values = (
            weather.get("airport_iata"),
            weather.get("temperature_c"),
            weather.get("humidity_percent"),
            weather.get("wind_speed_kmh"),
            weather.get("precipitation_mm"),
            weather.get("collected_at")
        )

        try:
            cursor.execute(query, values)
            db.commit()

            print(
                "Weather saved:",
                weather["temperature_c"], "°C |",
                weather["humidity_percent"], "%"
            )

        except Exception as error:
            db.rollback()
            print("Database insertion error:", error)

except KeyboardInterrupt:
    print("\nWeather consumer stopped.")

finally:
    consumer.close()
    cursor.close()
    db.close()
