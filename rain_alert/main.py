import os
from dotenv import load_dotenv
import requests

load_dotenv()
OWN_ENDPOINT = "https://api.openweathermap.org/data/2.8/onecall"
MY_LAT = 37.566536
MY_LON = 126.977966

weather_parameters = {
    "lat": MY_LAT,
    "lon": MY_LON,
    "appid": os.environ["OWM_API_KEY"],
    "units": "metric",
    "exclude": "current,minutely,daily",
}

response = requests.get(url="https://api.openweathermap.org/data/2.8/onecall", params=weather_parameters)
response.raise_for_status()
weather_data = response.json()
next_12_hours = weather_data["hourly"][:12]

will_rain = False

for hour_data in next_12_hours:
    weather_id = int(hour_data["weather"][0]["id"])
    if weather_id < 700:
        will_rain = True

if will_rain:
    print("Bring your umbrella! ☔️")
