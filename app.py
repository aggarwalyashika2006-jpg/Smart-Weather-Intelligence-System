import streamlit as st
import requests
import pandas as pd
import matplotlib.pyplot as plt
from dotenv import load_dotenv
import os

# Load API Key
load_dotenv()

API_KEY = os.getenv("API_KEY")

# Page Config
st.set_page_config(
    page_title="Smart Weather Intelligence System",
    page_icon="☁️",
    layout="centered"
)

# Sidebar
st.sidebar.title("🌍 Weather Navigation")

favorite_city = st.sidebar.selectbox(
    "⭐ Favorite Cities",
    ["Delhi", "Mumbai", "London", "Tokyo", "New York"]
)

city = st.sidebar.text_input(
    "Enter City Name",
    favorite_city
)

# Main Title
st.title("☁️ Smart Weather Intelligence System")

st.write("Modern weather analytics dashboard.")

# Button
if st.sidebar.button("Analyze Weather"):

    # API URL
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

    # API Request
    response = requests.get(url)

    data = response.json()

    # Error Handling
    if data["cod"] != 200:

        st.error("❌ City not found")

    else:

        # Weather Data
        temperature = data["main"]["temp"]

        humidity = data["main"]["humidity"]

        pressure = data["main"]["pressure"]

        wind_speed = data["wind"]["speed"]

        condition = data["weather"][0]["main"]

        description = data["weather"][0]["description"]

        icon = data["weather"][0]["icon"]

        icon_url = f"http://openweathermap.org/img/wn/{icon}@2x.png"

        # Icon
        st.image(icon_url, width=70)

        # Metrics
        col1, col2 = st.columns(2)

        with col1:
            st.metric("🌡️ Temperature", f"{temperature} °C")
            st.metric("💧 Humidity", f"{humidity}%")

        with col2:
            st.metric("🌬️ Wind Speed", f"{wind_speed} m/s")
            st.metric("📈 Pressure", f"{pressure} hPa")

        # Description
        st.subheader("☁️ Description")

        st.success(description.title())

        # Comfort Score
        st.subheader("📊 Comfort Score")

        score = 100

        if temperature > 35:
            score -= 20

        if humidity > 80:
            score -= 15

        if wind_speed > 15:
            score -= 10

        st.progress(score)

        st.write(f"Comfort Score: {score}/100")

        # Recommendations
        st.subheader("🧠 Recommendations")

        if temperature > 35:
            st.warning("🥤 Stay hydrated.")

        if condition.lower() == "rain":
            st.info("☔ Carry umbrella.")

        if wind_speed > 15:
            st.warning("🌪️ Avoid outdoor activities.")

        # DataFrame
        weather_df = pd.DataFrame({
            "Parameter": [
                "Temperature",
                "Humidity",
                "Wind Speed",
                "Pressure"
            ],
            "Value": [
                temperature,
                humidity,
                wind_speed,
                pressure
            ]
        })

        # SMALL PIE CHART
        st.subheader("🥧 Weather Distribution")

        fig1, ax1 = plt.subplots(figsize=(2, 2))

        ax1.pie(
            weather_df["Value"],
            labels=None,
            autopct="%1.1f%%",
            textprops={'fontsize': 5}
        )

        plt.tight_layout()

        st.pyplot(fig1)

        # SMALL LINE CHART
        st.subheader("📈 Weather Trend")

        fig2, ax2 = plt.subplots(figsize=(3, 1.5))

        ax2.plot(
            weather_df["Parameter"],
            weather_df["Value"],
            marker="o",
            linewidth=1,
            markersize=3
        )

        ax2.tick_params(axis='x', labelsize=5)

        ax2.tick_params(axis='y', labelsize=5)

        plt.tight_layout()

        st.pyplot(fig2)

        # Save Report
        report_name = f"weather_report_{city}.csv"

        weather_df.to_csv(report_name, index=False)

        st.success(f"📁 Report saved: {report_name}")

        # Download Button
        with open(report_name, "rb") as file:

            st.download_button(
                label="⬇️ Download Report",
                data=file,
                file_name=report_name,
                mime="text/csv"
            )