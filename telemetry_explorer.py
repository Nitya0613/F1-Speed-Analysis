import requests
import pandas as pd
import matplotlib.pyplot as plt

BASE_URL = "https://api.openf1.org/v1"

print("🏎️ F1 Telemetry Explorer")
print("------------------------")

print("Welcome! Let's explore Formula 1 car telemetry.")


year = int(input("\n Enter the F1 season year"))
country = input("Enter the Grand Prix country")

url = f"{BASE_URL}/sessions"

params = {
    "year": year,
    "country_name": country
}

response = requests.get(url, params=params)

if response.status_code == 200:
    sessions = response.json()

    print("\nSessions found:")

    for session in sessions:
        print(
        session.get("session_name", "Unknown session"),
        "|",
        session.get("meeting_name", "Unknown Grand Prix"),
        "|",
        "Session Key:",
        session.get("session_key", "Unknown")
    )

else:
    print("Error fetching session data:", response.status_code)




# Let the user select a session

if not sessions:
    print("No sessions found for this selection.")

else:
    print("\nChoose a session:")

    for index, session in enumerate(sessions, start=1):
        print(
            index,
            "-",
            session.get("session_name", "Unknown session")
        )

    choice = int(input("\nEnter your choice: "))

    if 1 <= choice <= len(sessions):
        selected_session = sessions[choice - 1]

        session_key = selected_session["session_key"]

        print("\nYou selected:")
        print("Session:", selected_session.get("session_name"))
        print("Session Key:", session_key)

    else:
        print("Invalid selection.")


# Fetch drivers from the selected session

drivers_url = f"{BASE_URL}/drivers"

drivers_params = {
    "session_key": session_key
}

drivers_response = requests.get(
    drivers_url,
    params=drivers_params
)

if drivers_response.status_code == 200:

    drivers = drivers_response.json()

    print("\nDrivers participating in this session:")
    print("--------------------------------------")

    for driver in drivers:
        print(
            "Driver Number:", driver["driver_number"],
            "| Name:", driver.get("full_name", "Unknown"),
            "| Team:", driver.get("team_name", "Unknown")
        )

else:
    print("Error fetching drivers:", drivers_response.status_code)


# Let the user select a driver

if not drivers:
    print("No driver information found.")

else:
    driver_number = int(
        input("\nEnter the driver number you want to analyse: ")
    )

    selected_driver = next(
        (
            driver for driver in drivers
            if driver["driver_number"] == driver_number
        ),
        None
    )

    if selected_driver is None:
        print("Invalid driver number.")

    else:
        print("\nSelected Driver:")
        print("Name:", selected_driver.get("full_name"))
        print("Team:", selected_driver.get("team_name"))
        print("Number:", selected_driver["driver_number"])


# Fetch laps completed by the selected driver

laps_url = f"{BASE_URL}/laps"

laps_params = {
    "session_key": session_key,
    "driver_number": driver_number
}

laps_response = requests.get(
    laps_url,
    params=laps_params
)

if laps_response.status_code == 200:

    laps = laps_response.json()

    print("\nLaps completed by the driver:")
    print("-----------------------------")

    for lap in laps:
        print(
            "Lap:", lap["lap_number"],
            "| Duration:", lap.get("lap_duration"),
            "| Sector 1:", lap.get("duration_sector_1"),
            "| Sector 2:", lap.get("duration_sector_2"),
            "| Sector 3:", lap.get("duration_sector_3")
        )

else:
    print("Error fetching lap data:", laps_response.status_code)



# Let the user select a lap

if not laps:
    print("No lap data found for this driver.")

else:
    print("\nChoose a lap to analyse:")

    lap_number = int(input("Enter lap number: "))

    selected_lap = next(
        (
            lap for lap in laps
            if lap["lap_number"] == lap_number
        ),
        None
    )

    if selected_lap is None:
        print("Invalid lap number.")

    else:
        print("\nSelected Lap Information")
        print("------------------------")

        print("Lap Number:", selected_lap["lap_number"])
        print("Lap Duration:", selected_lap.get("lap_duration"))
        print("Sector 1:", selected_lap.get("duration_sector_1"))
        print("Sector 2:", selected_lap.get("duration_sector_2"))
        print("Sector 3:", selected_lap.get("duration_sector_3"))

        lap_start = selected_lap.get("date_start")

        print("Lap Start Time:", lap_start)




# Retrieve car telemetry for the selected lap

car_data_url = f"{BASE_URL}/car_data"

# Calculate the approximate start and end times of the lap
lap_start_time = pd.to_datetime(
    selected_lap["date_start"],
    utc=True)

print("\nDEBUG: Selected lap information")
print("Lap number:", selected_lap["lap_number"])
print("Lap start:", selected_lap.get("date_start"))
print("Lap duration:", selected_lap.get("lap_duration"))
print("Session key:", session_key)
print("Driver number:", driver_number)

lap_end_time = lap_start_time + pd.to_timedelta(
    selected_lap["lap_duration"],
    unit="s"
)

# Prepare the API filters
car_params = {
    "session_key": session_key,
    "driver_number": driver_number
}


print("\nFetching car telemetry...")

car_response = requests.get(
    car_data_url,
    params=car_params,
    timeout=30
)

if car_response.status_code == 200:

    telemetry = car_response.json()

    if telemetry:
        print("\nTelemetry retrieved successfully!")
        print("Total data points:", len(telemetry))

        
# Convert telemetry timestamps into datetime objects

df = pd.DataFrame(telemetry)

df["date"] = pd.to_datetime(
    df["date"],
    format="mixed",
    utc=True)

# Filter telemetry using the selected lap's time window

df = df[
    (df["date"] >= lap_start_time) &
    (df["date"] <= lap_end_time)
].copy()

# Sort telemetry chronologically

df = df.sort_values("date").reset_index(drop=True)

print("\nTelemetry for selected lap:")
print("Lap:", lap_number)
print("Total data points:", len(df))

print("\nFirst 5 telemetry records:")

print(
    df[
        ["date", "speed", "throttle", "brake", "rpm", "n_gear"]
    ].head()
)



# Calculate time difference between consecutive readings
df["time_diff"] = (
    df["date"].diff().dt.total_seconds()
)

# Convert speed from km/h to metres per second
df["speed_mps"] = df["speed"] / 3.6

# Calculate distance travelled between readings
df["distance_step"] = (
    df["speed_mps"] * df["time_diff"]
)

# Calculate cumulative distance
df["distance"] = df["distance_step"].fillna(0).cumsum()

print("\nDistance calculation:")
print(df[["speed", "time_diff", "distance"]].head(10))

print("\nApproximate distance covered:", round(df["distance"].iloc[-1]), "metres")


# Display all three telemetry graphs together

fig, axes = plt.subplots(
    3, 1,
    figsize=(14, 13),
    sharex=True,
    gridspec_kw={"height_ratios": [2, 1.5, 1]}
)

driver_name = selected_driver.get(
    "full_name", "Selected Driver"
)

# Graph 1: Speed
axes[0].plot(
    df["distance"],
    df["speed"],
    label="Speed",
    linewidth=1.5
)

axes[0].set_ylabel("Speed (km/h)")
axes[0].set_title(
    f"{country} GP {year} | Lap {lap_number} | {driver_name}"
)
axes[0].grid(True)
axes[0].legend()

# Graph 2: Throttle
axes[1].plot(
    df["distance"],
    df["throttle"],
    label="Throttle",
    linewidth=1.5
)

axes[1].set_ylabel("Throttle (%)")
axes[1].set_ylim(0, 105)
axes[1].grid(True)
axes[1].legend()

# Graph 3: Brake
axes[2].plot(
    df["distance"],
    df["brake"],
    label="Brake",
    linewidth=1.5
)

axes[2].set_ylabel("Brake")
axes[2].set_yticks([0, 1])
axes[2].set_yticklabels(["OFF", "ON"])
axes[2].set_ylim(-0.15, 1.15)
axes[2].tick_params(axis="y", labelsize=9)
axes[2].set_xlabel("Distance Along Lap (metres)")
axes[2].grid(True)
axes[2].legend()

plt.tight_layout()
plt.show()

# Calculate maximum speed

max_speed = df["speed"].max()
avg_speed = df["speed"].mean()
avg_throttle = df["throttle"].mean()
braking_events = (
    (df["brake"] == 1) &
    (df["brake"].shift(1) == 0)).sum()
full_throttle_percentage = (
    (df["throttle"] >= 99).mean() * 100)
distance_covered = df["distance"].iloc[-1]

print("\nDRIVER PERFORMANCE SUMMARY")
print("---------------------------")
print("Driver:", driver_name)
print("Maximum Speed:", round(max_speed, 2), "km/h")
print("Average Speed:", round(avg_speed, 2), "km/h")
print("Average Throttle:", round(avg_throttle, 2), "km/h")
print("Braking Events:", braking_events)
print(
    "Full Throttle:",
    round(full_throttle_percentage, 2),
    "%")
print ("Distance Covered:",round(distance_covered, 2),"metres")