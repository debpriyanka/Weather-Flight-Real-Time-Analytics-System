import os
import psycopg2
from dotenv import load_dotenv

# Load database credentials
load_dotenv()

try:
    connection = psycopg2.connect(
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT"),
        database=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD")
    )

    print("PostgreSQL connected successfully!")

    cursor = connection.cursor()

    cursor.execute("SELECT current_database();")
    result = cursor.fetchone()

    print("Connected Database:", result[0])

    cursor.close()
    connection.close()

except Exception as e:
    print("Database connection failed:", e)