#Preparation file creation for machine learning csv
import pandas as pd
import sqlite3

#connect to database
connection = sqlite3.connect("database/flights.db")
#Filter eligible United operated flights arriving at EWR

query = """
SELECT
    DAY_OF_WEEK,
    ORIGIN,
    CRS_ARR_TIME,
    CRS_ELAPSED_TIME,
    DISTANCE,
    ARR_DEL15
FROM flights
WHERE OP_UNIQUE_CARRIER = 'UA'
AND DEST = 'EWR'
AND CANCELLED = 0
AND DIVERTED = 0
AND ARR_DEL15 IS NOT NULL
"""

#Load the selected records into the dataframe
df = pd.read_sql_query(query, connection)
connection.close()

#Save prepared dataset
df.to_csv("data/united_ewr_2025.csv", index = False)

#Show basic info
print("Prepaared dataset successfully")
print("Number of flights:", len(df))

print("\nMissing values:")
print(df.isnull().sum())

print("\nTarget Distribution")
print(df["ARR_DEL15"].value_counts())