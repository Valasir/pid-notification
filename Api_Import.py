import requests
from datetime import datetime
import sys
TOPIC = sys.argv[1] if len(sys.argv) > 1 else "OWN TOPIC" # Replace with your own ntfy.sh topic


API_KEY = "OWN GOLEMIO API KEY" # Replace with your own Golemio API key
BASE_URL = "https://api.golemio.cz/v2/pid/departureboards"

headers = {
    "X-Access-Token": API_KEY,
    "Accept": "application/json"
}


params = {
    "names": "OWN STATION NAME", # Replace with your own OFFICIAL station name
    "limit": 30 
}

response = requests.get(BASE_URL, headers=headers, params=params)
if response.status_code == 200:
    data = response.json()
    departures = data.get("departures", [])
    count = 0
    cummulative_ansewr = ""
    print("Trains")
    for dep in departures:
        if (dep.get("trip", {}).get("headsign") == "Praha hl.n." or dep.get("trip", {}).get("headsign") == "Praha Masarykovo nádraží") and count < 5:
            route = dep.get("route", {}).get("short_name")
            headsign = dep.get("trip", {}).get("headsign")
            delay_seconds = dep.get("delay", {}).get("minutes") or 0
            dep_time = dep.get("departure_timestamp", {}).get("scheduled")
            dep_time_read = datetime.fromisoformat(dep_time).strftime("%H:%M")
            response = (f"Linka: {route} -> Směr: {headsign} | Zpoždění: {delay_seconds} min | Odjezd: {dep_time_read}")
            count += 1
            cummulative_ansewr += response + "\n"
    print(cummulative_ansewr)
    requests.post(
         f"https://ntfy.sh/{TOPIC}",
        data=cummulative_ansewr.encode("utf-8"),
        headers={"Title": "Train Info"})

else:
    print(f"Chyba {response.status_code}: {response.text}")
    requests.post(f"https://ntfy.sh/{TOPIC}", data = f"Chyba {response.status_code}: {response.text}", headers={"Title": "Chyba v API pozadavku"})
