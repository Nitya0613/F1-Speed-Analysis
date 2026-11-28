
import requests
import pandas as pd
import matplotlib.pyplot as plt

BASE_URL = "https://api.jolpi.ca/ergast/f1"


def get_json(url):
    response = requests.get(url, timeout=30)
    response.raise_for_status()
    return response.json()


def time_to_seconds(lap_time):
    """Convert a lap time such as 1:34.123 into seconds."""
    parts = str(lap_time).split(":")

    if len(parts) == 2:
        return int(parts[0]) * 60 + float(parts[1])

    return float(parts[0])


print("🏎️ F1 Race Lap Explorer")

year = int(input("Enter season year: "))
grand_prix = input("Enter Grand Prix name: ").strip().lower()
country = input("Enter country: ").strip().lower()
lap_number = int(input("Enter lap number: "))

# 1. Get the race calendar
schedule_url = f"{BASE_URL}/{year}/races.json"
schedule_data = get_json(schedule_url)

races = schedule_data["MRData"]["RaceTable"]["Races"]

# 2. Find the race using its name and country
matching_races = []

for race in races:
    race_name = race["raceName"].lower()
    race_country = race["Circuit"]["Location"]["country"].lower()

    if grand_prix in race_name and country == race_country:
        matching_races.append(race)

if not matching_races:
    print("Race not found. Check the Grand Prix name and country.")
    print("\nAvailable races in this season:")

    for race in races:
        print(
            race["raceName"],
            "|",
            race["Circuit"]["Location"]["country"]
        )

    raise SystemExit

race = matching_races[0]
round_number = race["round"]

print(f"\nRace found: {race['raceName']}")
print(f"Round: {round_number}")

# 3. Get the selected lap's timing data
lap_url = (
    f"{BASE_URL}/{year}/{round_number}"
    f"/laps/{lap_number}.json"
)

lap_data = get_json(lap_url)

lap_races = lap_data["MRData"]["RaceTable"]["Races"]

if not lap_races:
    print("No lap data found for this race.")
    raise SystemExit

lap_records = lap_races[0].get("Laps", [])

if not lap_records:
    print("That lap number does not exist.")
    raise SystemExit

timings = lap_records[0].get("Timings", [])

# 4. Get driver names from race results
results_url = (
    f"{BASE_URL}/{year}/{round_number}/results.json"
)

results_data = get_json(results_url)

results = results_data["MRData"]["RaceTable"]["Races"][0]["Results"]

driver_names = {}

for result in results:
    driver = result["Driver"]

    driver_names[driver["driverId"]] = (
        driver["givenName"] + " " + driver["familyName"]
    )

# 5. Build a table
rows = []

for timing in timings:
    driver_id = timing["driverId"]
    lap_time = timing["time"]

    rows.append({
        "Driver": driver_names.get(driver_id, driver_id),
        "Position": int(timing["position"]),
        "Lap Time": lap_time,
        "Lap Time (seconds)": time_to_seconds(lap_time)
    })

df = pd.DataFrame(rows)
df = df.sort_values("Position")

print(f"\nLap {lap_number} results:")
print(df.to_string(index=False))

# 6. Draw the graph
plt.figure(figsize=(12, 6))

plt.figure(figsize=(12, 6))

plt.bar(
    df["Driver"],
    df["Lap Time (seconds)"]
)

# Zoom in on the differences between lap times
minimum = df["Lap Time (seconds)"].min()
maximum = df["Lap Time (seconds)"].max()

plt.ylim(minimum - 2, maximum + 2)

plt.title(
    f"{race['raceName']} {year} | Lap {lap_number}"
)

plt.xlabel("Driver")
plt.ylabel("Lap time (seconds)")
plt.xticks(rotation=45)

plt.tight_layout()
plt.show()
