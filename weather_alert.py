import requests

DOMAIN = "open-meteo.com"

def get_coordinates(city_name):
    geo_url = f"https://geocoding-api.{DOMAIN}/v1/search?name={city_name}&count=1&language=en&format=json"
    response = requests.get(geo_url, timeout=5)
    data = response.json()
    if "results" in data and len(data["results"]) > 0:
        location = data["results"][0]
        return location["latitude"], location["longitude"], location["name"], location.get("country", "")
    return None

def get_weather(city_name):
    try:
        coords = get_coordinates(city_name)
        if not coords:
            print(f"City '{city_name}' not found. Please check the spelling.\n")
            return

        lat, lon, name, country = coords
        weather_url = f"https://api.{DOMAIN}/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true"
        weather_res = requests.get(weather_url, timeout=5).json()
        current = weather_res["current_weather"]

        temp = current["temperature"]
        windspeed = current["windspeed"]

        print(f"\n--- Live Weather for {name}, {country} ---")
        print(f"Temperature : {temp}°C")
        print(f"Wind Speed  : {windspeed} km/h")

        if temp > 35:
            print("ALERT: High temperature! Stay hydrated.")
        elif temp < 15:
            print("ALERT: Cold weather conditions.")
        else:
            print("Weather conditions are normal.")
        print("------------------------------------------\n")

    except requests.exceptions.RequestException:
        print("Network error! Please check your internet connection.\n")

if __name__ == "__main__":
    while True:
        city = input("Enter city name (or type 'exit' to quit): ").strip()
        if city.lower() == "exit":
            break
        if city:
            get_weather(city)
