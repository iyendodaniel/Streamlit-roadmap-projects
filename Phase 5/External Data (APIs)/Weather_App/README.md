# 🌦️ Weather Info Dashboard (Streamlit + OpenWeatherMap API)

A simple and responsive weather app built with **Streamlit** that fetches real-time weather data using the **OpenWeatherMap API**. Enter a city name and instantly get temperature, weather condition, humidity, wind speed, and a visual icon.

---

## 📌 Features

- User inputs a city name
- Fetches live weather data using OpenWeatherMap
- Displays:
  - Temperature (°C)
  - Weather condition & description
  - Humidity (%)
  - Wind speed (m/s)
  - Weather icon
- Handles:
  - Empty input
  - Invalid city name
  - API errors

---

## 🧰 Technologies Used

- Python
- [Streamlit](https://streamlit.io/)
- [OpenWeatherMap API](https://openweathermap.org/)
- `requests` for HTTP API calls
- JSON parsing

---

## 🗂️ Folder Structure

Weather_Info_Dashboard/
│
├── weather_dashboard.py # Main Streamlit app
├── screenshot.png # UI preview (optional)
├── README.md # You're reading it!


---

## ▶️ How to Run

1. Install Streamlit and Requests (if you haven’t already):
  pip install streamlit requests
2. Run the app:
  streamlit run weather.py
3.Enter a city name in the input box and click "Get Weather".

## 🌐 API Integration Logic
- The app sends a GET request to:
  https://api.openweathermap.org/data/2.5/weather
- With parameters:
params = {
    "q": city,
    "appid": YOUR_API_KEY,
    "units": "metric"
}
- Handles:
200 OK: Displays weather data
404: City not found
Other errors: Displays a general error message

## 📘 What You'll Learn
- Working with public APIs
- Making GET requests using requests
- Handling JSON responses
- Building interactive Streamlit interfaces
- Error handling and feedback to users


## 📸 Screenshot

![Weather app](screenshot.png)

---

Made by Iyendo Daniel Okeoghene
@Seeker — aspiring backend developer, automation engineer, and ethical hacker.