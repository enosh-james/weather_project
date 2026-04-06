import requests

API_KEY = "5ce9e67f5f42b329baf90af0a8b1be64"
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

def get_weather(city):
    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }
    response = requests.get(BASE_URL, params=params)
    if response.status_code == 200:
        return response.json()
    else:
        return None

def display_weather(data, city):
    temp = data["main"]["temp"]
    feels_like = data["main"]["feels_like"]
    humidity = data["main"]["humidity"]
    wind_speed = data["wind"]["speed"]
    description = data["weather"][0]["description"]

    print("\n" + "="*40)
    print(f"  Weather in {city.upper()}")
    print("="*40)
    print(f"  Condition   : {description.capitalize()}")
    print(f"  Temperature : {temp}°C (Feels like {feels_like}°C)")
    print(f"  Humidity    : {humidity}%")
    print(f"  Wind Speed  : {wind_speed} m/s")
    print("="*40 + "\n")

def main():
    print("Welcome to Weather Dashboard!")
    while True:
        city = input("Enter city name (or 'quit' to exit): ").strip()
        if city.lower() == "quit":
            print("Goodbye!")
            break
        if not city:
            print("Please enter a city name.")
            continue
        print(f"\nFetching weather for {city}...")
        data = get_weather(city)
        if data:
            display_weather(data, city)
        else:
            print(f"Could not find weather for '{city}'. Check spelling and try again.\n")

main()
