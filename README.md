# 🏎️ F1 Speed & Telemetry Analysis

## Project Overview

This project explores Formula 1 racing data through Python, data analysis, and visualisation.

It combines historical race statistics, lap-time exploration, real-time-style telemetry analysis using publicly available data, and comparative driver performance analysis.

The goal is to understand driver performance, racing speed, and telemetry patterns through data.

## Features

### 1. Historical F1 Analysis
- Analyses historical Formula 1 race data from 1950 to 2020.
- Explores average racing speeds at the Albert Park circuit.
- Generates graphs using Matplotlib.

### 2. Race Lap Explorer
- Retrieves Formula 1 session and lap information.
- Allows users to select a season, Grand Prix, and lap.
- Displays driver lap timings using the Jolpica-F1 API.

### 3. Telemetry Explorer
- Retrieves publicly available car telemetry using the OpenF1 API.
- Allows selection of a season, Grand Prix, session, driver, and lap.
- Visualises speed, throttle, and brake data.
- Calculates approximate lap distance and performance statistics.

### 4. Driver Comparison
- Compares two drivers from the same session and lap.
- Calculates maximum speed, average speed, average throttle, braking events, and full-throttle percentage.
- Generates comparative speed, throttle, and brake graphs.

## Technologies Used

- **Python:** Core programming language.
- **Pandas:** Data manipulation and analysis.
- **Matplotlib:** Data visualisation and graph generation.
- **Requests:** Sending HTTP requests to public APIs.
- **FastF1:** Formula 1 data exploration.
- **OpenF1 API:** Public telemetry and session data.
- **Jolpica-F1 API:** Historical and race-result information.
- **Git & GitHub:** Version control and project management.
- **Visual Studio Code:** Development environment.


## Installation and Setup

### 1. Open the project folder

```bash
# Open the project folder
cd F1-Speed-Analysis
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

**Windows PowerShell:**

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install required libraries

```bash
pip install pandas matplotlib requests fastf1
```

### 5. Run the project

Execute the Python scripts individually using:

```bash
python main.py
python historical_test.py
python race_lap_explorer.py
python telemetry_explorer.py
python driver_comparison.py
```

## Data Sources

This project uses the following data sources:

- **Kaggle F1 Dataset:** Historical Formula 1 data used for race statistics and circuit speed analysis.
- **Jolpica-F1 API:** Race results, session information, and lap-time data.
- **OpenF1 API:** Publicly available Formula 1 session, driver, lap, and car telemetry data.

Data retrieved from public APIs may vary depending on the season and session selected.
