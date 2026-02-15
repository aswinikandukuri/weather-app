import requests

# Step 1: Ask city name
city = input("Enter city name: ")

try:
    # Step 2: Get latitude & longitude from city name
    geo_url = f"https://geocoding-api.open-meteo.com/v1/search?name={city}&count=1"
    geo_response = requests.get(geo_url).json()

    if "results" not in geo_response:
        print("City not found.")
        exit()

    latitude = geo_response["results"][0]["latitude"]
    longitude = geo_response["results"][0]["longitude"]

    # Step 3: Get weather data using coordinates
    weather_url = (
        f"https://api.open-meteo.com/v1/forecast?"
        f"latitude={latitude}&longitude={longitude}"
        f"&current_weather=true"
    )

    weather_response = requests.get(weather_url).json()

    current = weather_response["current_weather"]

    print("\n🌤 Weather Report")
    print("----------------")
    print("📍City:", city)
    print("🌡Temperature:", current["temperature"], "°C")
    print("🌪️Wind Speed:", current["windspeed"], "km/h")
    print("☁ Weather Code:", current["weathercode"])

except Exception as e:
    print("Error:", e)