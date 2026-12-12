# Real-Time-Weather-Alert-Python
A Python command-line application that fetches live weather details for any city using the **Open-Meteo API** and displays alerts based on temperature conditions.

## ✨ Features
- **Live Weather Data:** Displays real-time Temperature (°C) and Wind Speed (km/h) for any searched city.
- **Temperature Alerts:** 
  - Alerts when the temperature goes above **35°C** (*High temperature! Stay hydrated.*).
  - Alerts when the temperature drops below **15°C** (*Cold weather conditions.*).
  - Displays normal status when conditions are moderate.
- **Error Handling:** Handles invalid city names and network connection errors gracefully.
- **No API Key Needed:** Uses the free Open-Meteo Geocoding and Forecast APIs.

## 🛠️ Prerequisites
Make sure Python is installed on your system, then install the `requests` library:
```bash
pip install requests




🚀 How to Run

1. Clone this repository or download the Python script.
2. Open your terminal or command prompt in the project directory.
3.Run the program:
python weather_alert.py
4.Enter a city name when prompted (or type exit to close the program).

Enter city name (or type 'exit' to quit): Hyderabad

--- Live Weather for Hyderabad, India ---
Temperature : 32.5°C
Wind Speed : 14.2 km/h
Weather conditions are normal.
------------------------------------------


🙏 Credits

• Weather data provided by Open-Meteo.com (CC BY 4.0).
