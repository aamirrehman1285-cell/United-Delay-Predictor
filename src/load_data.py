import pandas as pd
import sqlite3

#This code was used for manually storing the monthly data below is 
#Read January and february file
#df = pd.read_csv("data/February.zip")
#connect database
#connection = sqlite3.connect("database/flights.db")
#insert Jan record in flight table
#df.to_sql("flights", connection, if_exists="append", index=False)

#connection.close()
#print("February files loaded successfully")
#print("Total record:", len(df))

#effiecient way to store multiple months
months = ["March", "April", "May", "June", "July", "August",
"September", "October", "November", "December"]

connection = sqlite3.connect("database/flights.db")

for month in months:
    print("Loading", month)
    df = pd.read_csv("data/" + month + ".zip")
    df.to_sql("flights", connection, if_exists="append", index=False)

    print(month, "Successfully loaded")
    print("Records", len(df))

connection.close()
print("All remaining months loaded successfully")