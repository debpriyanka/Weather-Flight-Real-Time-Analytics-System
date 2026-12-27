Weather and Flight Real-Time Analytics System
1. Project Overview
The Weather and Flight Real-Time Analytics System is designed to monitor flight movements and weather conditions at Kempegowda International Airport, Bengaluru (BLR).

The system collects real-time flight information and weather data using external APIs. Apache Kafka is used to stream the collected data, Python consumers process the incoming messages, and PostgreSQL stores the processed information.

Apache Superset is used to create interactive dashboards for the general public and airport flight operations team.
2. Project Objectives
- Collect flight arrival and departure information for Bengaluru Airport.
- Collect current weather conditions.
- Process and transform incoming data using Python.
- Use Apache Kafka for real-time data streaming.
- Store processed data in PostgreSQL.
- Create interactive dashboards using Apache Superset.
- Provide useful insights into airport traffic, flight delays and weather conditions.
3. Technologies Used
Technology	Purpose
Python	Data collection and processing
Aviationstack API	Flight information
Open-Meteo API	Weather information
Apache Kafka	Real-time data streaming
PostgreSQL	Database storage
Apache Superset	Dashboard creation
Ubuntu / WSL	Development environment
SQL	Data transformation and analysis

4. System Architecture
The system follows this architecture:
       Aviationstack API
              |
              v
       Flight Producer
              |
              v
       Kafka Topic
       flight_data
              |
              v
       Flight Consumer
              |
              v
          PostgreSQL
              |
              |
              v
       Apache Superset
       Flight Dashboard


        Open-Meteo API
              |
              v
       Weather Producer
              |
              v
       Kafka Topic
       weather_data
              |
              v
       Weather Consumer
              |
              v
          PostgreSQL
              |
              |
              v
       Apache Superset
       Weather Dashboard


5. Data Collection
5.1 Flight Data
Flight information is collected using the Aviationstack API.

The system collects two types of flight movements:
- ARRIVAL: Flights arriving at Bengaluru Airport.
- DEPARTURE: Flights departing from Bengaluru Airport.
The flight producer fetches the data and publishes messages to the Kafka topic named flight_data.

Current collected records:
Movement Type	Records
Arrivals	100
Departures	200
Total	300

5.2 Weather Data
Weather information is collected using the Open-Meteo API.

The collected weather parameters include:
- Temperature
- Humidity
- Wind speed
- Precipitation
The weather producer publishes the collected information to the Kafka topic named weather_data.
6. Apache Kafka Implementation
Apache Kafka acts as the message streaming platform.

Two Kafka topics are used:
1. flight_data – Stores flight arrival and departure messages.
2. weather_data – Stores weather information.
Two independent consumers process the incoming messages:
- Flight Consumer
- Weather Consumer
The consumers extract the required information, apply transformations and insert the processed records into PostgreSQL.
7. Data Transformation
Data transformation is performed using Python before storing the records in PostgreSQL.

Important transformations include:
- Extracting required flight details from API responses.
- Identifying flight movement types as ARRIVAL or DEPARTURE.
- Extracting airline and flight numbers.
- Processing scheduled and estimated flight times.
- Converting timestamps into appropriate formats.
- Extracting weather measurements.
- Handling missing or unavailable values.
- Calculating flight delay information where available.
- Generating weather alert statuses.
8. PostgreSQL Database
The PostgreSQL database used in this project is:

airport_analytics

The database stores flight movement information, weather observations and analytical results.

Important database tables include:
- flight_movements
- flight_schedules
- weather_data
- airport_metrics
SQL views are created to simplify dashboard development.

Important views include:
- flight_dashboard_view
- hourly_traffic_view
- airport_kpi_view
- latest_weather_view
9. Dashboard Development
Apache Superset is used to create interactive dashboards.

Two dashboards are designed for different users.
9.1 General Public Dashboard
This dashboard provides information useful to passengers and the general public.

It includes:
- Flight arrivals and departures.
- Current temperature.
- Current humidity.
- Wind speed.
- Rainfall.
- Weather alert information.
9.2 Flight Operations Dashboard
This dashboard provides information useful for airport operations monitoring.

It includes:
- Total flight movements.
- Flight arrivals versus departures.
- Average flight delay.
- Average delay by airline.
- Flight traffic over time.
- Current weather conditions.
- Weather-related alert information.
10. Key Performance Indicators (KPIs)
The following metrics are used to monitor airport activity.
Metric	Description
Total Flights	Total number of recorded flight movements
Flight Arrivals	Number of arriving flights
Flight Departures	Number of departing flights
Average Delay	Average recorded flight delay
Airline-wise Delay	Average delay grouped by airline
Hourly Traffic	Flight movements over time
Temperature	Current airport temperature
Humidity	Current humidity level
Wind Speed	Current wind speed
Rainfall	Recorded precipitation