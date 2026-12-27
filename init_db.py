
import os
import psycopg2
from dotenv import load_dotenv

load_dotenv()

try:
    connection = psycopg2.connect(
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT"),
        database=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD")
    )

    cursor = connection.cursor()

    # Read SQL file
    with open("create_tables.sql", "r") as file:
        sql_commands = file.read()

    # Execute SQL commands
    cursor.execute(sql_commands)

    connection.commit()

    print("All database tables created successfully!")

    cursor.close()
    connection.close()

except Exception as e:
    print("Error:", e)
