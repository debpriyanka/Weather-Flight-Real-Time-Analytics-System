
import requests

url = "https://api.open-meteo.com/v1/forecast"

params = {
    "latitude": 13.1986,
    "longitude": 77.7066,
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

    print("Weather API connection successful!")
    print("Location: Bengaluru Airport")
    print("Temperature:", current["temperature_2m"], "°C")
    print("Humidity:", current["relative_humidity_2m"], "%")
    print("Wind Speed:", current["wind_speed_10m"], "km/h")
    print("Precipitation:", current["precipitation"], "mm")
    print("Observation Time:", current["time"])

except requests.exceptions.RequestException as error:
    print("Weather API request failed:", error)
