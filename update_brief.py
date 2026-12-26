import json
import urllib.request
from datetime import datetime, timezone

def fetch_weather(lat, lon):
    url = (
        f"https://api.open-meteo.com/v1/forecast"
        f"?latitude={lat}&longitude={lon}"
        f"&current=temperature_2m,apparent_temperature,wind_speed_10m,weather_code"
        f"&temperature_unit=fahrenheit&wind_speed_unit=mph"
    )
    with urllib.request.urlopen(url, timeout=15) as resp:
        data = json.loads(resp.read().decode())
    cur = data["current"]
    return {
        "tempF": round(cur["temperature_2m"]),
        "feelsLikeF": round(cur["apparent_temperature"]),
        "windMph": round(cur["wind_speed_10m"]),
        "code": cur["weather_code"],
    }

brief = {
    "updatedAt": datetime.now(timezone.utc).isoformat(),
    "weather": {
        "niseko": fetch_weather(42.8048, 140.6874),
        "annArbor": fetch_weather(42.2808, -83.7430),
        "nyc": fetch_weather(40.7128, -74.0060),
    },
    # You can plug RSS feeds or sports/news APIs into these sections later
    "sports": {
        "nfl": "Updated automatically — add your ESPN/RSS parser here.",
        "nba": "Updated automatically — add your ESPN/RSS parser here.",
        "umich": "Updated automatically — add your ESPN/RSS parser here.",
        "f1": "Updated automatically — add your F1/RSS parser here.",
        "epl": "Updated automatically — add your EPL/RSS parser here.",
    },
    "politics": "Add your neutral news RSS feed here.",
    "marketing": "Add your marketing RSS feed here.",
    "brainSnack": "Daily fact placeholder.",
}

with open("brief.json", "w", encoding="utf-8") as f:
    json.dump(brief, f, indent=2)
