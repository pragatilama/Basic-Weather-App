import requests

def get_weather(city):
    api_key = "3cd09be29f39797df6f0bbc86bc694ae"  # Paste your API key here
    base_url = "http://api.openweathermap.org/data/2.5/weather"
    params = {
        'q': city,
        'appid': api_key,
        'units': 'metric'  # Celsius
    }

    response = requests.get(base_url, params=params)
    data = response.json()

    if response.status_code == 200:
        print(f"\n📍 Weather in {data['name']}, {data['sys']['country']}:")
        print(f"🌡 Temperature: {data['main']['temp']}°C")
        print(f"💧 Humidity: {data['main']['humidity']}%")
        print(f"🌥 Condition: {data['weather'][0]['description'].title()}")
    else:
        print("❌ City not found or API error.")

# -------- Main Program --------
print("🌦 Welcome to the Weather App!")
city_name = input("Enter a city name: ")
get_weather(city_name)
