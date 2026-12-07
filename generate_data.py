import numpy as np
import pandas as pd

# same seed every time, so we get the same data on each run
np.random.seed(42)

# how many accident records we want
total_rows = 50000

# list of areas in Jaipur and how often accidents happen in each
areas = ["Malviya Nagar", "Vaishali Nagar", "Mansarovar", "C-Scheme",
         "Jhotwara", "Sanganer", "Raja Park", "Tonk Road",
         "Ajmer Road", "Bani Park", "Civil Lines", "Sodala"]
area_chances = [0.13, 0.10, 0.12, 0.06, 0.09, 0.08,
                0.07, 0.11, 0.10, 0.04, 0.04, 0.06]

# hours of the day: start with 1 for every hour
# then give rush hours a higher number so they get more accidents
hour_weights = np.ones(24)
hour_weights[8:11] = 3     # morning rush, 8 to 10 AM
hour_weights[17:22] = 4    # evening rush, 5 to 9 PM
hour_weights[0:5] = 0.5    # late night, fewer vehicles

# convert the weights into chances (they must add up to 1)
hour_chances = hour_weights / hour_weights.sum()

# all dates from Jan 2024 to Dec 2025
all_dates = pd.date_range("2024-01-01", "2025-12-31")

# make the main table
df = pd.DataFrame()
df["accident_id"] = np.arange(1, total_rows + 1)
df["accident_date"] = np.random.choice(all_dates, total_rows)
df["hour"] = np.random.choice(24, total_rows, p=hour_chances)
df["area"] = np.random.choice(areas, total_rows, p=area_chances)
df["road_type"] = np.random.choice(["Main Road", "Highway", "Lane", "Crossing"],
                                   total_rows, p=[0.40, 0.20, 0.15, 0.25])
df["weather"] = np.random.choice(["Clear", "Rain", "Fog", "Haze"],
                                 total_rows, p=[0.70, 0.12, 0.08, 0.10])
df["vehicle_type"] = np.random.choice(["Bike", "Car", "Auto", "Bus", "Truck"],
                                      total_rows, p=[0.45, 0.25, 0.12, 0.08, 0.10])

# now decide severity and injuries for each accident
severity_list = []
injury_list = []

for weather in df["weather"]:

    # in rain or fog, serious accidents are more likely
    if weather == "Rain" or weather == "Fog":
        chances = [0.55, 0.35, 0.10]
    else:
        chances = [0.70, 0.25, 0.05]

    severity = np.random.choice(["Minor", "Major", "Fatal"], p=chances)
    severity_list.append(severity)

    # more serious accident means more injuries
    if severity == "Minor":
        injuries = np.random.randint(0, 2)
    elif severity == "Major":
        injuries = np.random.randint(1, 5)
    else:
        injuries = np.random.randint(1, 6)
    injury_list.append(injuries)

df["severity"] = severity_list
df["injuries"] = injury_list

# save the data into a csv file
df.to_csv("accidents.csv", index=False)

# quick check
print("Total rows:", len(df))
print(df.head())
print(df["severity"].value_counts())