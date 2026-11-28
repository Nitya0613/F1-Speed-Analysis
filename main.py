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

# Race details we need
race_info = races[["raceId","name","year","circuitId"]]

#Rename to Grand Prix Name
race_info = race_info.rename(columns={"name" : "race_name"})

# Connect lap time with race information
data = data.merge(race_info, on="raceId", how="left")

# Connect race info and circuit details
circuits_info = circuits[["circuitId","name","country"]]
circuits_info = circuits_info.rename(columns={"name" : "circuit_name"})

data = data.merge(circuits_info, on="circuitId", how="left")

print("\n---Connected Data---")
print(data[["year","race_name","circuit_name","country","lap","milliseconds"]].head())

drivers = pd.read_csv("drivers.csv")
print("\n---Overview---")
print(drivers.head())
print("Columns: ", drivers.columns.tolist())

# Connect driver info and lap info
drivers_info = drivers[["driverId","forename","surname"]]

data = data.merge(drivers_info, on="driverId", how="left")

#Combine forename and surname
data["driver_name"] = data["forename"] + " " + data["surname"]

print("\n---Lap info with drivers---")
print(data[["driver_name","race_name","lap","milliseconds"]].head())


# Find 10 fastest laps
fastest_lap = data.sort_values("milliseconds")

print("\n---10 Fastest lap---")
print(fastest_lap[["driver_name","race_name","year","lap","time"]].head(10))