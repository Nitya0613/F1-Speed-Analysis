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
