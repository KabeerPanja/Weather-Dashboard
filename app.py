import streamlit as st
import requests
import pandas as pd
import matplotlib.pyplot as plt

# ---------------- CONFIG ----------------
API_KEY = "b1451cad6d3f476a1f2bdf7d07911bc1"

# ---------------- FUNCTIONS ----------------
def get_current_weather(city):
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
    response = requests.get(url)
    return response.json()

def get_forecast(city):
    url = f"https://api.openweathermap.org/data/2.5/forecast?q={city}&appid={API_KEY}&units=metric"
    response = requests.get(url)
    return response.json()

# ---------------- UI ----------------
st.set_page_config(page_title="Weather Dashboard", layout="wide")
st.title("🌤 Real-Time Weather Dashboard")

city = st.text_input("Enter City Name")

if city:
    weather = get_current_weather(city)

    if weather["cod"] != 200:
        st.error("City not found.")
    else:
        # Extract Data
        temp = weather["main"]["temp"]
        feels_like = weather["main"]["feels_like"]
        humidity = weather["main"]["humidity"]
        wind_speed = weather["wind"]["speed"]
        condition = weather["weather"][0]["description"].title()
        city_name = weather["name"]

        # Display Weather Info
        st.subheader(f"📍 Weather in {city_name}")

        col1, col2 = st.columns([1, 3])

        with col1:
            st.image("Weather_icon.jfif")

        with col2:
            st.metric("Temperature", f"{temp} °C")
            st.metric("Feels Like", f"{feels_like} °C")
            st.metric("Humidity", f"{humidity}%")
            st.metric("Wind Speed", f"{wind_speed} m/s")
            st.write(f"**Condition:** {condition}")

        # ---------------- BAR CHART ----------------
        st.subheader("🌡 Temperature Comparison")

        temp_df = pd.DataFrame({
            "Metric": ["Temperature", "Feels Like"],
            "Value": [temp, feels_like]
        })

        st.bar_chart(temp_df.set_index("Metric"))

        # ---------------- DONUT CHART ----------------
        st.subheader("💧 Humidity Distribution")

        fig1, ax1 = plt.subplots(figsize=(3, 3))
        ax1.pie(
            [humidity, 100 - humidity],
            labels=["Humidity", "Remaining Air"],
            autopct='%1.1f%%',
            wedgeprops=dict(width=0.4)
        )
        
        st.pyplot(fig1, use_container_width=False)

        # ---------------- WIND SPEED COMPARISON ----------------
        st.subheader("Wind Speed Comparison")

        wind_df = pd.DataFrame({
            "Category": ["Current Wind Speed", "Reference Max (20 m/s)"],
            "Speed": [wind_speed, 20]
        })

        st.bar_chart(wind_df.set_index("Category"))

        # ---------------- FORECAST ----------------
        forecast = get_forecast(city)

        if forecast["cod"] == "200":
            st.subheader("📈 5-Day Temperature Forecast")

            forecast_list = forecast["list"]

            forecast_data = {
                "Datetime": [],
                "Temperature": []
            }

            for item in forecast_list:
                forecast_data["Datetime"].append(item["dt_txt"])
                forecast_data["Temperature"].append(item["main"]["temp"])

            forecast_df = pd.DataFrame(forecast_data)

            st.line_chart(
                forecast_df.set_index("Datetime")
            )