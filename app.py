import streamlit as st
import pandas as pd
import plotly.express as px
from weather_api import get_weather
from alert_system import check_alerts
import time

st.set_page_config(page_title="Live Weather Monitor", layout="centered")

st.title("🌦️ Live Weather Monitoring System")

city = st.text_input("Enter City Name", "London")
refresh_rate = st.slider("Refresh Rate (seconds)", 5, 60, 10)

data_placeholder = st.empty()

while True:
    weather = get_weather(city)

    if weather.get("cod") != 200:
        st.error("City not found!")
        break

    temp = weather["main"]["temp"]
    humidity = weather["main"]["humidity"]
    pressure = weather["main"]["pressure"]
    wind = weather["wind"]["speed"]

    df = pd.DataFrame({
        "Metric": ["Temperature (°C)", "Humidity (%)", "Pressure (hPa)", "Wind Speed (m/s)"],
        "Value": [temp, humidity, pressure, wind]
    })

    with data_placeholder.container():
        st.subheader(f"📍 Weather in {city}")
        st.table(df)

        alerts = check_alerts(temp, humidity)
        for alert in alerts:
            st.warning(alert)

        fig = px.bar(df, x="Metric", y="Value", title="Live Weather Metrics")
        st.plotly_chart(fig, use_container_width=True)

    time.sleep(refresh_rate)
