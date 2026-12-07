# Jaipur Traffic Accident Analysis

Finds when and where accidents happen in Jaipur and what makes them serious.
The data is simulated with NumPy, not real police data.

## Tools
Python, NumPy, pandas, seaborn, MySQL, SQL

## Files
- generate_data.py : creates the data (accidents.csv)
- schema.sql : creates the MySQL table
- load_to_mysql.py : loads the csv into MySQL
- queries.sql : SQL queries for the charts
- dashboard.ipynb : makes the 6 charts
- dashboard.png : final dashboard

## How to run
1. Run generate_data.py
2. Run schema.sql in MySQL Workbench
3. Run load_to_mysql.py (change your_password first)
4. Open dashboard.ipynb and run all cells

## Dashboard
![Dashboard](dashboard.png)
