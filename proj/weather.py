import requests
import json

API_KEY = "5af3a81321b6e43153b5af57f53e7bff"
LAST_WEATHER_FILE = "last_weather.json"

def get_weather_data(city):
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
    try:
        response = requests.get(url, timeout=10)
        data = response.json()

        if response.status_code == 200:
            weather_info = {
                "city": city.title(),
                "temp": data["main"]["temp"],
                "feels_like": data["main"]["feels_like"],
                "humidity": data["main"]["humidity"],
                "wind_speed": data["wind"]["speed"],
                "description": data["weather"][0]["description"].title(),
                "lat": data["coord"]["lat"],
                "lon": data["coord"]["lon"]
            }

            with open(LAST_WEATHER_FILE, "w") as f:
                json.dump(weather_info, f, indent=4)

            return {"status": "success", "data": weather_info}
        else:
            return {"status": "error", "message": data.get("message", "Unknown error")}
    except requests.RequestException as e:
        return {"status": "error", "message": str(e)}
