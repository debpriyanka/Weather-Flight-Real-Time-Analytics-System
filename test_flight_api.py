
import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("FLIGHT_API_KEY")

if not API_KEY:
    raise ValueError("FLIGHT_API_KEY not found. Check your .env file.")

url = "https://api.aviationstack.com/v1/flights"

params = {
    "access_key": API_KEY,
    "dep_iata": "BLR",
    "limit": 10
}

try:
    response = requests.get(url, params=params, timeout=30)
    response.raise_for_status()

    result = response.json()

    if "error" in result:
        print("API Error:", result["error"])
    else:
        flights = result.get("data", [])

        print("API connection successful!")
        print("Number of flight records:", len(flights))

        for flight in flights:
            airline = flight.get("airline") or {}
            flight_info = flight.get("flight") or {}
            departure = flight.get("departure") or {}
            arrival = flight.get("arrival") or {}

            print("------------------------------")
            print("Flight:", flight_info.get("iata"))
            print("Airline:", airline.get("name"))
            print("Status:", flight.get("flight_status"))
            print("From:", departure.get("airport"))
            print("To:", arrival.get("airport"))
            print("Scheduled departure:", departure.get("scheduled"))

except requests.exceptions.RequestException as error:
    print("Request failed:", error)
