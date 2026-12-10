import sqlite3

# Connect to the database
connection = sqlite3.connect("database/flights.db")

# Read the SQL schema
with open("sql/queries.sql", "r") as file:
    queries = file.read()

cursor = connection.cursor()

for result in queries.split(";"):
    if result.strip():
        cursor.execute(result)
        print(cursor.fetchone())

connection.close