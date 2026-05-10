import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime

# ----------------------------------------
# PAGE TITLE
# ----------------------------------------

st.set_page_config(page_title="Weather Forecast Dashboard")

st.markdown(
    "<h1 style='text-align: center;'>🌦️ Weather Forecast & Alert Dashboard</h1>",
    unsafe_allow_html=True
)

st.write("Python-based Weather Monitoring System")

# ----------------------------------------
# SAMPLE WEATHER DATABASE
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
# CITY SELECTION
# ----------------------------------------

city = st.selectbox(
    "Select City",
    list(weather_database.keys())
)

# ----------------------------------------
# FETCH WEATHER DATA
# ----------------------------------------

data = weather_database[city]

temperature = data["temperature"]
humidity = data["humidity"]
weather = data["weather"]
wind_speed = data["wind_speed"]

# ----------------------------------------
# DISPLAY WEATHER
# ----------------------------------------

st.subheader("📊 Current Weather")

col1, col2 = st.columns(2)

with col1:
    st.metric("🌡️ Temperature", f"{temperature} °C")

with col2:
    st.metric("💧 Humidity", f"{humidity}%")

col3, col4 = st.columns(2)

with col3:
    st.metric("☁️ Weather", weather)

with col4:
    st.metric("💨 Wind Speed", f"{wind_speed} m/s")

# ----------------------------------------
# ALERT SYSTEM
# ----------------------------------------

st.subheader("🚨 Weather Alerts")

alerts = []

if temperature > 38:
    alerts.append("🔥 High Temperature Alert")

if humidity > 85:
    alerts.append("💧 High Humidity Alert")

if "rain" in weather.lower():
    alerts.append("🌧️ Rain Alert")

if "storm" in weather.lower():
    alerts.append("⛈️ Storm Warning")

if alerts:
    for alert in alerts:
        st.error(alert)
else:
    st.success("✅ No severe weather alerts")

# ----------------------------------------
# CREATE DATAFRAME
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

# ----------------------------------------
# DISPLAY TABLE
# ----------------------------------------

st.subheader("📁 Weather Report")

st.dataframe(df)

# ----------------------------------------
# DOWNLOAD CSV
# ----------------------------------------

csv = df.to_csv(index=False)

st.download_button(
    label="📥 Download CSV Report",
    data=csv,
    file_name=f"{city}_weather_report.csv",
    mime="text/csv"
)

# ----------------------------------------
# VISUALIZATION
# ----------------------------------------

st.subheader("📈 Weather Visualization")

values = [temperature, humidity]
labels = ["Temperature", "Humidity"]

fig, ax = plt.subplots(figsize=(6,4))

ax.bar(labels, values, color=["orange", "skyblue"])

ax.set_title(f"Weather Analysis - {city}")

st.sidebar.title("🌍 Weather Dashboard")

st.sidebar.info(
    """
    This application simulates weather forecasting
    and automated alert generation using Python.
    """
)

st.pyplot(fig)