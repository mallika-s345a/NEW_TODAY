import requests
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("1433a47f2d39e6c41cd3a2da439b52ad")

def get_weather(city):

    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

    response = requests.get(url)

    data = response.json()

    if data["cod"] != 200:
        return "Unknown weather"

    temp = data["main"]["temp"]

    condition = data["weather"][0]["main"]

    return f"{temp}°C with {condition}"