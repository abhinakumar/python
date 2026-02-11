import os
import requests
from dotenv import load_dotenv

city = "Kanpur"
load_dotenv()
api_key = os.getenv("WEATHER_API_KEY")
print(api_key)

url = "https://api.openweathermap.org/data/2.5/weather"
params = {
    'q': city,
    'appid': api_key,
    'units': 'metric'
}
res = requests.get(url, params=params)
if res.status_code == 200:
    data = res.json()
    print("Temperature:", data['main']['temp'], "°C")
else:
    print("Request Failed:", res.status_code)

