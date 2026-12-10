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
