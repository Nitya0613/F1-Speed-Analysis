import pandas as pd
data = pd.read_csv("lap_times.csv")
print(data.head())

print("\n ---Overview---")
print("Total lap data: ",len(data))
print("Total columns: ", len(data.columns))
print("Columns:", data.columns.tolist())

print("Unique Races:", data['raceId'].nunique())
print("Unique Drivers", data['driverId'].nunique())

races = pd.read_csv("races.csv")
print("\n---Overview of Race data---")
print(races.head())
print("Columns:", races.columns.tolist())

circuits = pd.read_csv("circuits.csv")
print("\n---Overview of Circuit data---")
print(circuits.head())
print("Columns:", circuits.columns.tolist())