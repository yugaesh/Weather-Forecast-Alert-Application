import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime

# ----------------------------------------
# SAMPLE WEATHER DATA (SIMULATION MODE)
# ----------------------------------------

weather_database = {
    "Chennai": {
        "temperature": 39,
        "humidity": 88,
        "weather": "light rain",
        "wind_speed": 5
    },

    "Mumbai": {
        "temperature": 32,
        "humidity": 92,
        "weather": "heavy rain",
        "wind_speed": 7
    },

    "Delhi": {
        "temperature": 43,
        "humidity": 40,
        "weather": "clear sky",
        "wind_speed": 4
    },

    "Bangalore": {
        "temperature": 28,
        "humidity": 70,
        "weather": "cloudy",
        "wind_speed": 3
    }
}

# ----------------------------------------
# USER INPUT
# ----------------------------------------

city = input("Enter city name: ")

# ----------------------------------------
# CHECK CITY
# ----------------------------------------

if city not in weather_database:
    print("City data not available")
    exit()

# ----------------------------------------
# FETCH DATA
# ----------------------------------------

data = weather_database[city]

temperature = data["temperature"]
humidity = data["humidity"]
weather = data["weather"]
wind_speed = data["wind_speed"]

# ----------------------------------------
# DISPLAY WEATHER
# ----------------------------------------

print("\n===== CURRENT WEATHER =====")

print(f"City: {city}")
print(f"Temperature: {temperature}°C")
print(f"Humidity: {humidity}%")
print(f"Weather: {weather}")
print(f"Wind Speed: {wind_speed} m/s")

# ----------------------------------------
# ALERT SYSTEM
# ----------------------------------------

alerts = []

if temperature > 38:
    alerts.append("🔥 High Temperature Alert")

if humidity > 85:
    alerts.append("💧 High Humidity Alert")

if "rain" in weather.lower():
    alerts.append("🌧️ Rain Alert")

if "storm" in weather.lower():
    alerts.append("⛈️ Storm Warning")

# ----------------------------------------
# DISPLAY ALERTS
# ----------------------------------------

print("\n===== ALERTS =====")

if alerts:
    for alert in alerts:
        print(alert)
else:
    print("No severe weather alerts")

# ----------------------------------------
# CREATE REPORT
# ----------------------------------------

report = {
    "Date": [datetime.now()],
    "City": [city],
    "Temperature": [temperature],
    "Humidity": [humidity],
    "Weather": [weather],
    "Wind Speed": [wind_speed]
}

df = pd.DataFrame(report)

csv_file = f"reports/{city}_weather_report.csv"

df.to_csv(csv_file, index=False)

print(f"\nCSV Report Saved: {csv_file}")

# ----------------------------------------
# VISUALIZATION
# ----------------------------------------

values = [temperature, humidity]
labels = ["Temperature", "Humidity"]

plt.figure(figsize=(6,4))

plt.bar(labels, values)

plt.title(f"Weather Analysis - {city}")

chart_file = f"outputs/{city}_chart.png"

plt.savefig(chart_file)

print(f"Chart Saved: {chart_file}")

plt.show()