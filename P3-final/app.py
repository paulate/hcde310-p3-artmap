# app.py: Art From a Place, for a geography teacher planning a lesson.
# Two APIs: Nominatim (what is this place, where is it, what country is it in?) + Art Institute of Chicago (what art is connected to it?).
# "Jakarta" -> Nominatim -> "Indonesia" -> Art Institute: art from Jakarta, then more from the rest of Indonesia.
# The map: each artwork's "made in" place is looked up with Nominatim too, so it gets a pin and a distance.
# Saved data: lesson.json (the teacher's lesson list) and places.json (places already looked up).
from math import asin, cos, radians, sin, sqrt

import requests
from flask import Flask, redirect, render_template, request

from lesson import add_to_lesson, load_lesson, remove_from_lesson
from museum import artworks_about
from places import find_place, load_places

app = Flask(__name__)

ART_FIELDS = ["title", "artist", "made_in", "date", "image", "link", "lat", "lon"]
NEW_PINS_PER_SEARCH = 8      # Nominatim allows 1 lookup a second, so a first search could be slow. Cap the new lookups.


def km_between(lat1, lon1, lat2, lon2):
    """Distance in km between two points on the globe (the haversine formula)."""
    lat1, lon1, lat2, lon2 = map(radians, [lat1, lon1, lat2, lon2])
    a = sin((lat2 - lat1) / 2) ** 2 + cos(lat1) * cos(lat2) * sin((lon2 - lon1) / 2) ** 2
    return round(2 * 6371 * asin(sqrt(a)))


def add_pins(artworks, center=None):
    """Give each artwork a lat/lon (where it was made) and, if we know the searched place, a distance_km.
    An artwork with no pin still shows in the list: a failed or skipped lookup never breaks the page."""
    saved = load_places()
    new_lookups = 0
    for art in artworks:
        art["lat"] = art["lon"] = art["distance_km"] = None
        name = art["made_in"]
        if name == "unknown":
            continue
        if name not in saved:
            if new_lookups >= NEW_PINS_PER_SEARCH:
                continue                                       # no pin this time; it may get one on the next search
            new_lookups += 1
        try:
            spot = find_place(name)
        except requests.RequestException:
            continue                                           # Nominatim is down: the art still shows, without a pin
        saved[name] = spot
        if spot and spot.get("lat") is not None:
            art["lat"], art["lon"] = spot["lat"], spot["lon"]
            if center:
                art["distance_km"] = km_between(*center, art["lat"], art["lon"])


def search_page(place="", country=None, city=None, wider=None, center=None, error=None):
    return render_template("index.html", place=place, country=country, city=city, wider=wider, center=center,
                           error=error, lesson_count=len(load_lesson()))


@app.route("/")
def home():
    return search_page()


@app.route("/search")
def search():
    typed = request.args.get("place", "").strip()
    if not typed:
        return search_page(error="Type a place to search.")
    try:
        here = find_place(typed)                              # API 1: what is this place?
        if here is None:
            return search_page(place=typed, error=f"We couldn't find \"{typed}\". Check the spelling, or try a nearby city.")
        names = list(dict.fromkeys([typed, here["name"]]))   # what they typed + Nominatim's name ("Special Capital Region of Jakarta")
        city = artworks_about(names)                          # API 2: art made there, named in the title, or about it
        wider = None
        if here["country"] and here["country"] not in names:
            shown = {art["link"] for art in city[1]}
            wider = artworks_about([here["country"]], skip=shown)   # API 2 again, with API 1's country as input
    except requests.RequestException:
        return search_page(place=typed, error="Something's down. Please try again in a few minutes.")

    center = (here["lat"], here["lon"]) if here.get("lat") is not None else None
    add_pins(city[1] + (wider[1] if wider else []), center)   # API 1 again, once per "made in" place (saved after the first time)
    return search_page(place=typed, country=here["country"], city=city, wider=wider, center=center)


@app.route("/save", methods=["POST"])
def save():
    art = {key: request.form.get(key, "") for key in ART_FIELDS}
    for key in ["lat", "lon"]:                                # form values arrive as text: turn them back into numbers
        try:
            art[key] = float(art[key])
        except ValueError:
            art[key] = None
    if art["link"]:
        add_to_lesson(art)
    return redirect("/lesson")                                # redirect, so a reload doesn't save twice


@app.route("/remove", methods=["POST"])
def remove():
    remove_from_lesson(request.form.get("link", ""))
    return redirect("/lesson")


@app.route("/lesson")
def lesson():
    return render_template("lesson.html", artworks=load_lesson())


if __name__ == "__main__":
    app.run(debug=True)
