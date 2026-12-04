import requests


# Taking city name as input from user
def get_city():
    while True:
        city = input("\nEnter city name: ").strip()

        if city:
            return city

        print("City name cannot be empty!")


# Find city coordinates
def get_coordinates(city):
    url = "https://geocoding-api.open-meteo.com/v1/search"

    params = {
        "name": city,
        "count": 1,
        "language": "en",
        "format": "json"
    }

    response = requests.get(url, params=params, timeout=10)
    response.raise_for_status()

    data = response.json()

    if not data.get("results"):
        raise ValueError("City not found!")

    location = data["results"][0]

    return (
        location["latitude"],
        location["longitude"],
        location["name"],
        location.get("country", "Unknown")
    )


# Getting weather information
def get_weather(latitude, longitude):
    url = "https://api.open-meteo.com/v1/forecast"

    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": [
            "temperature_2m",
            "relative_humidity_2m",
            "apparent_temperature",
            "weather_code",
            "wind_speed_10m",
            "pressure_msl"
        ],
        "timezone": "auto"
    }

    response = requests.get(url, params=params, timeout=10)
    response.raise_for_status()

    data = response.json()

    return data["current"]


# Converting weather code into description
def get_condition(code):
    conditions = {
        0: "Clear sky",
        1: "Mainly clear",
        2: "Partly cloudy",
        3: "Overcast",
        45: "Fog",
        48: "Depositing rime fog",
        51: "Light drizzle",
        53: "Moderate drizzle",
        55: "Dense drizzle",
        61: "Slight rain",
        63: "Moderate rain",
        65: "Heavy rain",
        71: "Slight snowfall",
        73: "Moderate snowfall",
        75: "Heavy snowfall",
        80: "Rain showers",
        81: "Moderate rain showers",
        82: "Violent rain showers",
        95: "Thunderstorm",
        96: "Thunderstorm with hail",
        99: "Heavy thunderstorm with hail"
    }

    return conditions.get(code, "Unknown condition")


# 5. Display weather conditions
def display_weather(city, country, weather):
    print("\n" + "=" * 35)
    print(f"       WEATHER REPORT")
    print("=" * 35)

    print(f"Location       : {city}, {country}")
    print(f"Temperature    : {weather['temperature_2m']} °C")
    print(f"Feels like     : {weather['apparent_temperature']} °C")
    print(f"Condition      : {get_condition(weather['weather_code'])}")
    print(f"Humidity       : {weather['relative_humidity_2m']}%")
    print(f"Wind speed     : {weather['wind_speed_10m']} km/h")
    print(f"Pressure       : {weather['pressure_msl']} hPa")

    print("=" * 35)


# 6. Final Output of Combined Code
def main():
    print("WELCOME TO PYTHON WEATHER APP")

    try:
        city = get_city()

        latitude, longitude, city_name, country = get_coordinates(city)

        weather = get_weather(latitude, longitude)

        display_weather(city_name, country, weather)

    except requests.exceptions.Timeout:
        print("Error: Request timed out. Try again.")

    except requests.exceptions.ConnectionError:
        print("Error: Check your internet connection.")

    except requests.exceptions.HTTPError as error:
        print(f"HTTP Error: {error}")

    except requests.exceptions.RequestException as error:
        print(f"Network Error: {error}")

    except (ValueError, KeyError) as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()