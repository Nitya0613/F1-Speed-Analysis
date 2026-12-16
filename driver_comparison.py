import requests
import pandas as pd
import matplotlib.pyplot as plt

BASE_URL = "https://api.openf1.org/v1"

print("🏎️ F1 DRIVER COMPARISON")
print("----------------------")

print("Compare two Formula 1 drivers using telemetry data.") 

# Select season and Grand Prix

year = int(input("\nEnter the F1 season year: "))
country = input("Enter the Grand Prix country: ")

url = f"{BASE_URL}/sessions"

params = {
    "year": year,
    "country_name": country}

response = requests.get(url, params=params)

if response.status_code == 200:
    sessions = response.json()

    print("\nSessions found:")

    for session in sessions:
        print(
            session.get("session_name", "Unknown session"),
            "|",
            session.get("meeting_name", "Unknown Grand Prix"),
            "| Session Key:",
            session.get("session_key", "Unknown")
        )

else:
    print("Error fetching session data:", response.status_code)

# Select a session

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

        print("\nSelected Session:")
        print("Session:", selected_session.get("session_name"))
        print("Session Key:", session_key)

    else:
        print("Invalid selection.")    


# Fetch drivers participating in the session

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

    # Remove duplicate driver records
    unique_drivers = {}

    for driver in drivers:
        unique_drivers[driver["driver_number"]] = driver

    drivers = list(unique_drivers.values())

    print("\nAvailable Drivers:")
    print("------------------")

    for driver in drivers:
        print(
            "Number:", driver["driver_number"],
            "| Name:", driver.get("full_name", "Unknown"),
            "| Team:", driver.get("team_name", "Unknown")
        )

else:
    print("Error fetching drivers:", drivers_response.status_code)\


# Select two drivers for comparison

if len(drivers) < 2:
    print("Not enough drivers available for comparison.")

else:
    driver1_number = int(
        input("\nEnter the first driver's number: ")
    )

    driver2_number = int(
        input("Enter the second driver's number: ")
    )

    selected_driver1 = next(
        (
            driver for driver in drivers
            if driver["driver_number"] == driver1_number
        ),
        None
    )

    selected_driver2 = next(
        (
            driver for driver in drivers
            if driver["driver_number"] == driver2_number
        ),
        None
    )

    if selected_driver1 is None or selected_driver2 is None:
        print("Invalid driver selection.")

    elif driver1_number == driver2_number:
        print("Please select two different drivers.")

    else:
        print("\nDrivers Selected for Comparison")
        print("--------------------------------")

        print(
            "Driver 1:",
            selected_driver1.get("full_name")
        )

        print(
            "Driver 2:",
            selected_driver2.get("full_name")
        )            
# Select lap for comparison

lap_number = int(
    input("\nEnter the lap number to compare: ")
)

print("\nSelected Lap:", lap_number)

# Fetch lap data for both drivers

laps_url = f"{BASE_URL}/laps"

def fetch_driver_lap(driver_number):

    params = {
        "session_key": session_key,
        "driver_number": driver_number,
        "lap_number": lap_number
    }

    response = requests.get(
        laps_url,
        params=params
    )

    if response.status_code == 200:
        laps = response.json()

        if laps:
            return laps[0]

        else:
            return None

    else:
        print("Error fetching lap data:", response.status_code)
        return None


# Retrieve lap information

driver1_lap = fetch_driver_lap(driver1_number)
driver2_lap = fetch_driver_lap(driver2_number)


# Check whether both drivers have lap data

if driver1_lap is None or driver2_lap is None:

    print("\nLap data unavailable for one or both drivers.")

else:

    print("\nLap Data Retrieved Successfully!")

    print(
        selected_driver1.get("full_name"),
        "| Lap Time:",
        driver1_lap.get("lap_duration")
    )

    print(
        selected_driver2.get("full_name"),
        "| Lap Time:",
        driver2_lap.get("lap_duration")
    )


# Fetch car telemetry for a driver

car_data_url = f"{BASE_URL}/car_data"

def fetch_car_telemetry(driver_number):

    params = {
        "session_key": session_key,
        "driver_number": driver_number
    }

    response = requests.get(
        car_data_url,
        params=params,
        timeout=30
    )

    if response.status_code == 200:
        telemetry = response.json()

        if telemetry:
            return pd.DataFrame(telemetry)

        else:
            return None

    else:
        print(
            "Error fetching telemetry:",
            response.status_code
        )
        return None


# Retrieve telemetry for both drivers

print("\nFetching telemetry for both drivers...")

driver1_telemetry = fetch_car_telemetry(driver1_number)

driver2_telemetry = fetch_car_telemetry(driver2_number)


# Check telemetry retrieval

if driver1_telemetry is None or driver2_telemetry is None:

    print("Telemetry unavailable for one or both drivers.")

else:

    print("\nTelemetry retrieved successfully!")

    print(
        selected_driver1.get("full_name"),
        "| Data points:",
        len(driver1_telemetry)
    )

    print(
        selected_driver2.get("full_name"),
        "| Data points:",
        len(driver2_telemetry)
    )


# Extract telemetry for the selected lap

def filter_lap_telemetry(telemetry, lap_data):

    lap_start_time = pd.to_datetime(
        lap_data["date_start"],
        utc=True
    )

    lap_end_time = lap_start_time + pd.to_timedelta(
        lap_data["lap_duration"],
        unit="s"
    )

    telemetry["date"] = pd.to_datetime(
        telemetry["date"],
        format="mixed",
        utc=True
    )

    lap_df = telemetry[
        (telemetry["date"] >= lap_start_time) &
        (telemetry["date"] <= lap_end_time)
    ].copy()

    lap_df = lap_df.sort_values(
        "date"
    ).reset_index(drop=True)

    return lap_df


# Filter both drivers' telemetry

driver1_lap_df = filter_lap_telemetry(
    driver1_telemetry,
    driver1_lap
)

driver2_lap_df = filter_lap_telemetry(
    driver2_telemetry,
    driver2_lap
)


# Display filtered data

print("\nSelected Lap Telemetry")

print(
    selected_driver1.get("full_name"),
    "| Data points:",
    len(driver1_lap_df)
)

print(
    selected_driver2.get("full_name"),
    "| Data points:",
    len(driver2_lap_df)
)    

# Calculate distance travelled during a lap

def calculate_distance(df):

    df = df.copy()

    df["time_diff"] = (
        df["date"].diff().dt.total_seconds()
    )

    df["speed_mps"] = df["speed"] / 3.6

    df["distance_step"] = (
        df["speed_mps"] * df["time_diff"]
    )

    df["distance"] = (
        df["distance_step"].fillna(0).cumsum()
    )

    return df


# Calculate distance for both drivers

driver1_lap_df = calculate_distance(driver1_lap_df)

driver2_lap_df = calculate_distance(driver2_lap_df)


# Display calculated distances

print("\nDistance Calculation")

print(
    selected_driver1.get("full_name"),
    "| Distance:",
    round(driver1_lap_df["distance"].iloc[-1]),
    "metres"
)

print(
    selected_driver2.get("full_name"),
    "| Distance:",
    round(driver2_lap_df["distance"].iloc[-1]),
    "metres"
)



def calculate_statistics(df):

    statistics = {}

    statistics["max_speed"] = df["speed"].max()

    statistics["average_speed"] = df["speed"].mean()

    statistics["average_throttle"] = df["throttle"].mean()

    # Count the moments when braking begins
    braking = df["brake"] > 0

    braking_events = (
        braking & ~braking.shift(1, fill_value=False)
    )

    statistics["braking_events"] = braking_events.sum()

    # Percentage of samples with throttle at 99% or above
    statistics["full_throttle_percentage"] = (
        (df["throttle"] >= 99).mean() * 100
    )

    return statistics


# Calculate statistics for both drivers

driver1_stats = calculate_statistics(driver1_lap_df)
driver2_stats = calculate_statistics(driver2_lap_df)


print("\nDRIVER PERFORMANCE COMPARISON")
print("-----------------------------")

metrics = [
    ("Maximum Speed", "max_speed", "km/h"),
    ("Average Speed", "average_speed", "km/h"),
    ("Average Throttle", "average_throttle", "%"),
    ("Braking Events", "braking_events", ""),
    ("Full Throttle", "full_throttle_percentage", "%")
]

for label, key, unit in metrics:

    value1 = driver1_stats[key]
    value2 = driver2_stats[key]

    print(f"\n{label}")

    print(
        selected_driver1.get("full_name"),
        ":",
        round(value1, 2),
        unit
    )

    print(
        selected_driver2.get("full_name"),
        ":",
        round(value2, 2),
        unit
    )


# DRIVER TELEMETRY COMPARISON GRAPHS

fig, axes = plt.subplots(
    3,
    1,
    figsize=(12, 10),
    sharex=True
)

# Speed Comparison

axes[0].plot(
    driver1_lap_df["distance"],
    driver1_lap_df["speed"],
    label=selected_driver1.get("full_name")
)

axes[0].plot(
    driver2_lap_df["distance"],
    driver2_lap_df["speed"],
    label=selected_driver2.get("full_name")
)

axes[0].set_ylabel("Speed (km/h)")
axes[0].set_title("Speed Comparison")
axes[0].legend()
axes[0].grid(True)


# Throttle Comparison

axes[1].plot(
    driver1_lap_df["distance"],
    driver1_lap_df["throttle"],
    label=selected_driver1.get("full_name")
)

axes[1].plot(
    driver2_lap_df["distance"],
    driver2_lap_df["throttle"],
    label=selected_driver2.get("full_name")
)

axes[1].set_ylabel("Throttle (%)")
axes[1].set_title("Throttle Comparison")
axes[1].legend()
axes[1].grid(True)


# Brake Comparison

axes[2].plot(
    driver1_lap_df["distance"],
    driver1_lap_df["brake"],
    label=selected_driver1.get("full_name")
)

axes[2].plot(
    driver2_lap_df["distance"],
    driver2_lap_df["brake"],
    label=selected_driver2.get("full_name")
)

axes[2].set_ylabel("Brake")
axes[2].set_xlabel("Approximate Distance (metres)")
axes[2].set_title("Brake Comparison")
axes[2].legend()
axes[2].grid(True)


plt.tight_layout()
plt.show()
