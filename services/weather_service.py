import requests
from config import BASE_URL
from config import WEATHER_CODES


class WeatherService:

    @staticmethod
    def fetch_weather(city: str) -> dict:
        """
        Fetch weather data for a given city using Open-Meteo.
        No API key required.
        """

        if not city:
            raise ValueError("City name cannot be empty.")

        try:
            # Step 1: Get latitude & longitude from city name
            geo_response = requests.get(
                "https://geocoding-api.open-meteo.com/v1/search",
                params={"name": city, "count": 1},
                timeout=10
            )

            geo_response.raise_for_status()
            geo_data = geo_response.json()

            if "results" not in geo_data:
                raise Exception("City not found.")

            location = geo_data["results"][0]
            latitude = location["latitude"]
            longitude = location["longitude"]

            # Step 2: Get weather using coordinates
            weather_response = requests.get(
                "https://api.open-meteo.com/v1/forecast",
                params={
                    "latitude": latitude,
                    "longitude": longitude,
                    "current_weather": True,
                    "hourly": "relativehumidity_2m"
                },
                timeout=10
            )

            weather_response.raise_for_status()

        except requests.exceptions.Timeout:
            raise Exception("Request timed out.")

        except requests.exceptions.RequestException:
            raise Exception("Network error occurred.")

        weather_data = weather_response.json()

        code = weather_data["current_weather"]["weathercode"]
        description = WEATHER_CODES.get(code, "Unknown Condition")

        return {
            "city": location["name"],
            "country": location["country"],
            "temperature": weather_response.json()["current_weather"]["temperature"],
            "humidity": weather_response.json()["hourly"]["relativehumidity_2m"][0],
            "description": description
        }