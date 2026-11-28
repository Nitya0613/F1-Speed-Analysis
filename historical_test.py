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
