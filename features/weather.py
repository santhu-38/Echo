import requests


def get_weather(city="Hyderabad"):
    try:
        url = f"https://wttr.in/{city}?format=j1"
        response = requests.get(url)
        data = response.json()

        current = data["current_condition"][0]

        weather = {
            "city": city,
            "temperature": current["temp_C"],
            "feels_like": current["FeelsLikeC"],
            "humidity": current["humidity"],
            "description": current["weatherDesc"][0]["value"]
        }

        return weather

    except Exception as e:
        print("Weather Error:", e)
        return None
    

