import requests

API_KEY = "233b88d84bc62e10dcc65dca3426c156"

def fetch_aqi(lat, lon):
    url = (
        "https://api.openweathermap.org/data/2.5/air_pollution"
        f"?lat={lat}&lon={lon}&appid={API_KEY}"
    )

    response = requests.get(url)

    print("STATUS CODE:", response.status_code)
    print("RESPONSE TEXT:", response.text)

    if response.status_code != 200:
        return None

    data = response.json()

    if "list" not in data or len(data["list"]) == 0:
        return None

    pollution = data["list"][0]

    return {
        "aqi": pollution["main"]["aqi"],
        "pm2_5": pollution["components"]["pm2_5"],
        "pm10": pollution["components"]["pm10"]
    }
