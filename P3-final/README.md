# Art From a Place

*An HCDE 310 class example: what a P3 README can look like. It's a teaching demo, not a student project.*

## Who it's for

Middle and high school geography teachers planning a lesson on one place (a city or a country). They want real artworks that show the place, to start a discussion, but searching a museum site by place is slow, and most results are only loosely related.

## What they get

Type a place, see artworks from the Art Institute of Chicago connected to it (made there, named in the title, or about it), then more from the rest of its country, and save the ones they like to a lesson list. A map shows where each artwork was made and how far that is from the place they searched, and the lesson page maps the saved artworks. They can't get this from the museum's own search: it ranks everything with the word in it, mixes up places with the same name, and doesn't know that "Venezia" and "Venice" are the same city.

## Design choices, and why

- **Where it lives:** a web page on the teacher's laptop, because they plan lessons at a desk, not on the go.
- **The map:** next to the results, so the teacher can see at a glance which art is local and which is from across the country. Clicking a pin highlights its artworks in the list. Without JavaScript, the page still works: each card has a "See on map" link.
- **When it acts:** only when the teacher searches. No alerts: lesson planning happens on their schedule.
- **What it remembers:** the teacher's lesson list (`lesson.json`), so they can come back to it while planning, and the places it has already looked up (`places.json`), so a second search for the same place is fast.
- **What happens when things go wrong:**
  - The place doesn't exist or is misspelled: "We couldn't find ... Check the spelling, or try a nearby city."
  - Little or no art about a small city: the page says so, and the "More from Indonesia" section still gives the teacher something to use.
  - An API is down: "Something's down. Please try again in a few minutes." The page doesn't crash.
  - A pin can't be looked up (Nominatim is down, or too many new places at once): the artwork still shows, just without a pin or a distance.

## Technical choices, and why

- **Nominatim (OpenStreetMap):** turns what the teacher types into a place's English name and its country. That's what makes "Venezia" find art about Venice, and what makes the "More from [country]" section possible.
- **Art Institute of Chicago API:** finds artworks made in the place (`place_of_origin`), named in the title, or about it (`subject_titles`), with a phrase match, not the general search, so results are actually connected to the place.
- **Pins:** each artwork's "made in" place (`place_of_origin`) goes through Nominatim too, which gives its latitude and longitude. Those are saved in `places.json`, so each place is looked up only once. Nominatim allows one lookup a second, so a search looks up at most 8 new places (`NEW_PINS_PER_SEARCH` in `app.py`); the rest get pins on a later search.
- **Distance:** the haversine formula (`km_between` in `app.py`): the distance between two points on a globe.
- **The look and the map:** `static/style.css` and `static/map.js`, from the class UI lesson (the styled step). The map uses Leaflet with OpenStreetMap tiles.
- **Saved data:** two JSON files, one the teacher sees (the lesson) and one only the app uses (the place lookups). No database needed for one teacher on one laptop.
- No API keys needed, so there's no `.env` file.

## How to run it

1. Clone the repo and open the folder in VS Code.
2. Make a virtual environment: `python3 -m venv .venv`, then `source .venv/bin/activate` (Mac) or `.venv\Scripts\activate` (Windows).
3. Install: `pip install -r requirements.txt`
4. Run: `python3 app.py`, then open http://127.0.0.1:5000 (the first search for a place can take about 10 seconds while it looks up the pins)
5. Run the tests: `python3 -m pytest`

## How we used AI

Copilot drafted the templates and the first version of the search route; we wrote the data model, the "more from the country" search and the tests, and fixed Copilot's search, which used the museum's general `q=` search and returned unrelated art. (In a real project, the details go in `P3/ai_use.md`.)

## Limitations and next steps

**Limitations**
- Only one museum: places the Art Institute has little art about (most of Africa, many small cities) return few results.
- One teacher, one lesson: everyone using the same copy shares one `lesson.json`.
- The phrase search misses art whose subjects name a neighborhood or a region, not the city.
- A pin shows where the museum says the art was *made*, not what it shows. Cartier-Bresson's 1950 photos of Jakarta are pinned in France, 11,645 km away.
- A country or an island gets one pin in its middle, so those distances are rough.

**Next steps**
1. Let teachers name and keep more than one lesson (a unit often covers several places).
2. Add a second museum's API to cover more places.
3. Pin photographs by what they show (their subject), not where the photographer was from.

See `flow.md` for the flow diagram.
