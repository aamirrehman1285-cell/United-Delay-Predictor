import pandas as pd
import sqlite3
from sklearn.model_selection import train_test_split

#Connecting server
connection = sqlite3.connect("database/flights.db")

#Get eligible United flight as EWR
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
AND ARR_DEL15 IS NOT NULL;
"""

df = pd.read_sql_query(query, connection)
connection.close()

#Seperate predictor and target 
X = df.drop("ARR_DEL15", axis=1)
y = df["ARR_DEL15"]

#Split int training and testing data
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

#Show dataset sizes
print("Total flights:", len(df))
print("Training flights:", len(X_train))
print("Testing flights", len(X_test))

print("\nTraining target distribution:")
print(y_train.value_counts())

print("\nTesting target distribution:")
print(y_test.value_counts())