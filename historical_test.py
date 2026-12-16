import matplotlib.pyplot as plt
from fastf1.ergast import Ergast

print("Connecting to historical F1 data...")

ergast = Ergast()

# Get results from the 2023 Bahrain Grand Prix
results = ergast.get_race_results(season=2023, round=1)

# The first DataFrame contains that race's results
bahrain_results = results.content[0]


print("Data received!")
print(bahrain_results.head())

bahrain_results.to_csv("bahrain_2023_results.csv", index=False)

print("Results saved to CSV!")

print("\n Available Columns")
print(bahrain_results.columns.tolist())

# Sort drivers by finishing position
top_10 =bahrain_results.sort_values("position").head(10)

# Display the top 10 finishers
print("\nTop 10 finishers - Bahrain 2023:")
print(top_10[["position", "givenName", "familyName", "constructorName", "points"]])


# Combine each driver's first and last name
driver_names = top_10["givenName"] + " " + top_10["familyName"]

print("Top 10 rows:", len(top_10))
print(top_10[["givenName", "familyName", "points"]])
print("Points data type:", top_10["points"].dtype)

points = top_10["points"].tolist()

# Create the chart
plt.figure(figsize=(10, 6))
plt.barh(driver_names, points)

plt.title("Top 10 Finishers - Bahrain Grand Prix 2023")
plt.xlabel("Points")
plt.ylabel("Driver")
plt.gca().invert_yaxis()

plt.tight_layout()
plt.savefig("bahrain_points.png")
print("Graph saved!")

