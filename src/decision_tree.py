import pandas as pd
import sqlite3

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

# Connect to database
connection = sqlite3.connect("database/flights.db")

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

#seperate predictor and and target
X = df.drop("ARR_DEL15", axis=1)
y = df["ARR_DEL15"]

#split into training and testing data
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

#Categorical column
categorical_features = ["ORIGIN"]

#Prepare the data
preprocessor = ColumnTransformer(
    transformers=[
        ("cat", OneHotEncoder(handle_unknown="ignore"), categorical_features)
    ],
    remainder="passthrough"
)

#Decision tree model
model = Pipeline(
    steps=[
        ("preprocessor", preprocessor),
        ("classifier", DecisionTreeClassifier(max_depth=5, 
                                              random_state=42,
                                              class_weight="balanced"))
    ]
)

#Train
model.fit(X_train,y_train)

#Make prediction
y_pred = model.predict(X_test)

#Check results
print("Decision Tree Results")
print("Accuracy:", accuracy_score(y_test, y_pred))

print("\nClassification report:")
print(classification_report(y_test,y_pred))

print("\nConfusion Matrix")
print(confusion_matrix(y_test, y_pred))