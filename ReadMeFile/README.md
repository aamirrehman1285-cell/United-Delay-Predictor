# Predicting United Airlines Flight Delays at Newark Liberty International Airport

## 1. Project Overview

This project uses historical flight information from the Bureau of Transportation Statistics (BTS) to predict whether a United Airlines flight arriving at Newark Liberty International Airport (EWR) will be delayed by 15 minutes or more.

The project uses SQL and Python to prepare and analyze flight data, then compares three machine learning models:

- Logistic Regression
- Decision Tree
- Random Forest

Each model is tested with and without class balancing to examine how well it identifies delayed flights.

## 2. Project Structure

The project is organized into the following folders:

```text
Airline Project/
│
├── data/
│   └── united_ewr_2025.csv
│
├── database/
│   └── flights.db
│
├── notebooks/
│
├── sql/
│   ├── queries.sql
│   └── schema.sql
│
├── src/
│   ├── database.py
│   ├── decision_tree.py
│   ├── load_data.py
│   ├── logistic_regression.py
│   ├── prepare_data.py
│   ├── random_forest.py
│   ├── train_model.py
│   └── visualizations.py
│
├── confusion_matrices.png
├── delay_distribution.png
└── model_comparison.png
```

## 3. Dataset and Database

The original dataset comes from the Bureau of Transportation Statistics (BTS) Airline On-Time Performance database.

The project uses flight records from January through December 2025. The database contains approximately 7 million original flight records.

The analysis focuses on:
- United-operated flights (`OP_UNIQUE_CARRIER = 'UA'`)
- Flights arriving at Newark Liberty International Airport (`DEST = 'EWR')
- Flights that were not cancelled or diverted

The final dataset contains 65,386 eligible flights.

### Downloading the Database

The SQLite database file is approximately 500 MB and is hosted separately because it exceeds GitHub's normal file-size limit.

1. Download the database using this Google Drive link:

   https://drive.google.com/file/d/1rnBxIsvnw0aEdNaGjuT6jQ_Jwbsv6KWI/view?usp=sharing

2. After downloading, locate the file named `flights.db`.
3. Open the project folder.
4. Open the `database` folder.
5. Place `flights.db` inside that folder.

The final location should be:

```text
Airline Project/database/flights.db
```

Do not rename the database file.

## 4. Requirements

You will need Python installed on your computer.

The project uses these Python libraries:

- pandas
- numpy
- scikit-learn
- matplotlib

SQLite is used for database storage and querying. Python's built-in `sqlite3` library connects Python to the database.

### Installing the Required Libraries

Open a terminal in the main project folder and enter:

```bash
pip install pandas numpy scikit-learn matplotlib
```

If `pip` does not work, try:

```bash
python -m pip install pandas numpy scikit-learn matplotlib
```

## 5. How to Run the Project

Follow these steps in order.

### Step 1: Open the Project

1. Download or clone this project repository.
2. Open the `Airline Project` folder in Visual Studio Code.
3. Open the VS Code terminal by selecting **Terminal → New Terminal**.
4. Make sure the terminal is located in the main project folder.

### Step 2: Make Sure the Database Is in Place

Check that the database file exists at:

```text
database/flights.db
```

The database is already populated with the BTS flight records. You do not need to import the original monthly files or run the database schema again.

### Step 3: Run the Database Queries

Run:

```bash
python src/database.py
```

This executes the SQL statements in `sql/queries.sql` to display database record counts and filtering results.

### Step 4: Prepare the Modeling Data

Run:

```bash
python src/prepare_data.py
```

This script prepares the flight data for the machine learning portion of the project.

### Step 5: Train and Evaluate the Models

Run:

```bash
python src/train_model.py
```

This script trains and evaluates the machine learning models using an 80/20 training and testing split.

The project compares Logistic Regression, Decision Tree, and Random Forest models, including class-balanced versions.

### Step 6: Generate the Visualizations

Run:

```bash
python src/visualizations.py
```

This script generates the project's charts and saves the resulting image files in the main project folder.

## 6. Project Results

The final dataset contains 65,386 eligible flights:
- 48,120 flights were not delayed.
- 17,266 flights were delayed by 15 minutes or more.

The balanced Random Forest model achieved approximately:
- **65.70% accuracy**
- **65.10% recall** for delayed flights
- **0.50 F1-score** for delayed flights

Class balancing helped the models identify delayed flights more effectively, although it reduced overall accuracy.

## 7. Important Notes

- The database file must be placed inside the `database` folder before running the scripts.
- The provided database is already populated. Do not run `src/load_data.py`, because it appends records and can create duplicates.
- The original BTS monthly ZIP files are not included in the GitHub repository.
- The project focuses on United-operated flights arriving at EWR during 2025.
- The model uses scheduled flight information and does not include weather data.

## 8. Data Source

Bureau of Transportation Statistics. Airline On-Time Performance Data.

https://www.transtats.bts.gov/ONTIME/

Original monthly data download page:

https://transtats.bts.gov/DL_SelectFields.aspx?gnoyr_VQ=FGJ&QO_fu146_anzr=