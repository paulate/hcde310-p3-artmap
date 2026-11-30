# places.py: ask Nominatim what a place is (its English name and its country), and remember it in places.json.
import json
import time

import requests

FILE = "places.json"
HEADERS = {"User-Agent": "hcde310-artmap-demo"}   # Nominatim asks who you are


def load_places():
    try:
        with open(FILE) as f:
            return json.load(f)
    except FileNotFoundError:
        return {}


def find_place(name):
    """Return {"name", "country", "kind"} for a place, or None. Checks places.json first."""
    places = load_places()
    if name in places:
        return places[name]                      # saved: no API call
    response = requests.get(
        "https://nominatim.openstreetmap.org/search",
        params={"q": name, "format": "jsonv2", "limit": 1, "addressdetails": 1, "accept-language": "en"},
        headers=HEADERS, timeout=10,
    )
    response.raise_for_status()
    time.sleep(1)                                # Nominatim allows 1 request per second
    results = response.json()
    if not results:
        places[name] = None                      # remember "not found" too
    else:
        r = results[0]
        places[name] = {
            "name": r["name"],                   # "Venezia" -> "Venice"
            "country": r["address"].get("country"),
            "kind": r.get("addresstype"),        # city, town, state, country...
        }
    with open(FILE, "w") as f:
        json.dump(places, f, indent=2)
    return places[name]
