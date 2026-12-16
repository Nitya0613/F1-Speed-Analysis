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