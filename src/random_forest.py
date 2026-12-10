import sqlite3
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

# Connect to the database
connection = sqlite3.connect("database/flights.db")

# Load eligible United flights arriving at EWR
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

df = pd.read_sql_query(query, connection)
connection.close()

# Separate features and target
X = df.drop("ARR_DEL15", axis=1)
y = df["ARR_DEL15"]

# Split data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# Identify categorical features
preprocessor = ColumnTransformer(
    transformers=[
        ("categorical", OneHotEncoder(handle_unknown="ignore"), ["ORIGIN"])
    ],
    remainder="passthrough"
)

# Random Forest model
model = Pipeline(steps=[
    ("preprocessor", preprocessor),
    ("classifier", RandomForestClassifier(
        n_estimators=100,
        max_depth=10,
        random_state=42,
        n_jobs=-1,
        class_weight="balanced"
    ))
])

# Train model
model.fit(X_train, y_train)

# predictions
predictions = model.predict(X_test)

# Evaluate  model
print("Accuracy:", accuracy_score(y_test, predictions))

print("\nClassification Report:")
print(classification_report(y_test, predictions))

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, predictions))
