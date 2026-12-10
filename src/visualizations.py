#Delay distribution chart
import sqlite3
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

connection = sqlite3.connect("database/flights.db")

query = """
SELECT
    ARR_DEL15,
    COUNT(*) AS flight_count
FROM flights
WHERE OP_UNIQUE_CARRIER = 'UA'
AND DEST = 'EWR'
AND CANCELLED = 0
AND DIVERTED = 0
AND ARR_DEL15 IS NOT NULL
GROUP BY ARR_DEL15
"""
df = pd.read_sql_query(query, connection)
connection.close()

labels = ["Not Delayed", "Delayed"]

#flight count
counts = df["flight_count"]

#Bar chart
plt.bar(labels, counts)

#Chart title and labels
plt.title("United Flights to EWR: Delayed vs. Not Delayed(2025)")
plt.xlabel("Flight Status")
plt.ylabel("Number of Flights")

#Display values above bar
for i, count in enumerate(counts):
    plt.text(i,count, str(count), ha="center", va="bottom")

#Save
plt.tight_layout()
plt.savefig("delay_distribution.png", dpi=300)

plt.show()

#Model comparison chart
models = [
    "Logistic Regression",
    "Decision Tree",
    "Balanced Logistic",
    "Balanced Decision Tree",
    "Random Forest",
    "Balanced Random Forest"
]

accuracy = [73.73, 74.06, 62.65, 64.71,73.82, 65.70]
recall = [3.65, 12.57, 66.46, 64.29, 1.33, 65.10]
f1_score = [0.07, 0.20, 0.48, 0.49, 0.03, 0.50]

plt.figure(figsize=(12, 6))

x = range(len(models))
width = 0.25

plt.bar([i - width for i in x], accuracy, width, label="Accuracy")
plt.bar(x, recall, width, label = "Delayed Recall")
plt.bar([i + width for i in x], [score * 100 for score in f1_score], width, label="Delayed F1")

plt.title("Comparison of Machine Learning Models")
plt.xlabel("Model")
plt.ylabel("Percentage (%)")
plt.xticks(list(x), models, rotation=25, ha="right")
plt.legend()

plt.tight_layout()
plt.savefig("model_comparison.png", dpi=300)
plt.show()

#Confusion Matrix Comparison

# Confusion Matrix Comparison

logistic_cm = np.array([
    [5899, 3726],
    [1158, 2295]
])

tree_cm = np.array([
    [6243, 3382],
    [1233, 2220]
])

forest_cm = np.array([
    [6342, 3283],
    [1205, 2248]
])

# Side by side chart
fig, axes = plt.subplots(1, 3, figsize=(15, 5))

matrices = [logistic_cm, tree_cm, forest_cm]

titles = [
    "Balanced Logistic Regression",
    "Balanced Decision Tree",
    "Balanced Random Forest"
]

for i, ax in enumerate(axes):
    ax.imshow(matrices[i], cmap="Blues")

    ax.set_title(titles[i])
    ax.set_xlabel("Predicted")
    ax.set_ylabel("Actual")

    ax.set_xticks([0, 1])
    ax.set_xticklabels(["Not Delayed", "Delayed"])

    ax.set_yticks([0, 1])
    ax.set_yticklabels(["Not Delayed", "Delayed"])

    # Display each value inside its square
    for row in range(2):
        for col in range(2):
            ax.text(col, row, matrices[i][row, col],
                    ha="center", va="center", color="black")

plt.suptitle("Confusion Matrix Comparison")
plt.tight_layout()
plt.savefig("confusion_matrices.png", dpi=300)
plt.show()
