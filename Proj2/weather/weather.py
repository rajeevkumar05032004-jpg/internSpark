import requests

# Function to get latitude and longitude
def get_location(city):
    url = f"https://geocoding-api.open-meteo.com/v1/search?name={city}&count=1"

    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()

        if "results" not in data:
            print("❌ City not found!")
            return None

        location = data["results"][0]
        return location["latitude"], location["longitude"], location["name"]

    except requests.exceptions.RequestException as e:
        print("Error:", e)
        return None


# Function to get weather
def get_weather(lat, lon):
    url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current=temperature_2m,wind_speed_10m"

    try:
        response = requests.get(url)
        response.raise_for_status()
        return response.json()

    except requests.exceptions.RequestException as e:
        print("Error:", e)
        return None


# Main Program
city = input("Enter City Name: ")

location = get_location(city)

if location:
    lat, lon, city_name = location

    weather = get_weather(lat, lon)

    if weather:
        current = weather["current"]

        print("\n========== WEATHER REPORT ==========")
        print("City        :", city_name)
        print("Temperature :", current["temperature_2m"], "°C")
        print("Wind Speed  :", current["wind_speed_10m"], "km/h")
        print("====================================")