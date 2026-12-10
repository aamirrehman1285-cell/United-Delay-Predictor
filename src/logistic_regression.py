import pandas as pd
import sqlite3

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report,confusion_matrix

#Connect to databse
connection = sqlite3.connect("database/flights.db")

#Get eligible united airles flights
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

#seperate the predictors and target
X = df.drop("ARR_DEL15", axis=1)
y = df["ARR_DEL15"]

# Split into training and testing data
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

#find numerical and categorical values
numerical_features = ["DAY_OF_WEEK", "CRS_ARR_TIME","CRS_ELAPSED_TIME","DISTANCE"]
categorical_features = ["ORIGIN"]

#Prepare data
preprocessor = ColumnTransformer(
transformers=[("num", StandardScaler(), numerical_features),("cat", OneHotEncoder(handle_unknown="ignore"), categorical_features)]
)

#make logistical regression model
model = Pipeline(
    steps=[
        ("preprocessor", preprocessor), 
        ("classifier", LogisticRegression(max_iter=1000, class_weight="balanced"))]
    )

#Train model
model.fit(X_train, y_train)

#Prediction time
y_pred = model.predict(X_test)

#Evaluate model
print("Logistic Regression Results")
print("Accuracy", accuracy_score(y_test, y_pred))

print("\nClassification Report:")
print(classification_report(y_test,y_pred))

print("\nConfusion Matrix")
print(confusion_matrix(y_test,y_pred))