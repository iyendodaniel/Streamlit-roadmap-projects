import streamlit as st
import requests

st.title("Weather Info Dashboard")

city = st.text_input("Enter a city name: ")

if st.button("Get Weather"):
        if not city:
            st.warning("Please input a city name!")
        else:
            api_key = "06f65e4de9529d60188bd880adc7d824"
            base_url = "https://api.openweathermap.org/data/2.5/weather"
            params = {
                "q": city,
                "appid": api_key,
                "units": "metric"
            }
            response = requests.get(base_url, params=params)
            if response.status_code == 200:
                data = response.json()
                city_name = data["name"]
                country = data["sys"]["country"]
                temp = data["main"]["temp"]
                humidity = data["main"]["humidity"]
                wind = data["wind"]["speed"]
                condition = data["weather"][0]["main"]
                description = data["weather"][0]["description"]
                icon = data["weather"][0]["icon"]

                st.subheader(f"Weather in {city_name}, {country}")
                st.write(f"**Condition:** {condition} ({description})")
                st.write(f"**Temperature:** {temp}°C")
                st.write(f"**Humidity:** {humidity}%")
                st.write(f"**Wind Speed:** {wind} m/s")

                icon_url = f"http://openweathermap.org/img/wn/{icon}@2x.png"
                st.image(icon_url)
            elif response.status_code == 404:
                st.error("That city doesn't seem to exist.")
            else:
                st.error("Something went wrong with the API.")