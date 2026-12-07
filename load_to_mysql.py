import pandas as pd
from sqlalchemy import create_engine

# read the csv file we made earlier
df = pd.read_csv("accidents.csv")

# make sure the date column is a proper date
df["accident_date"] = pd.to_datetime(df["accident_date"])

# connect to MySQL (change your_password to your real password)
engine = create_engine("mysql+mysqlconnector://root:Sales1234@localhost/jaipur_accidents")

# put all rows into the accidents table
df.to_sql("accidents", engine, if_exists="append", index=False)

print("Data loaded:", len(df), "rows")