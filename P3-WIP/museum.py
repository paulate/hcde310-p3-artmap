# museum.py: ask the Art Institute of Chicago for artworks connected to a place, keep only the fields we use.
import requests

FIELDS = "id,title,artist_title,image_id,place_of_origin,date_display"
HEADERS = {"AIC-User-Agent": "hcde310-artmap-demo"}       # without this, the museum answers 403
SEARCH_IN = ["place_of_origin", "title", "subject_titles"]  # made there, named in the title, or about it


def artworks_about(names, skip=(), limit=30):
    """Artworks connected to any of these place names (e.g. ["Jakarta", "Special Capital Region of Jakarta"]).
    Returns (total, artworks). Leaves out artworks whose link is in skip (so "more from the country" doesn't repeat the city's art)."""
    params = {"fields": FIELDS, "limit": limit}
    i = 0
    for name in names:
        for field in SEARCH_IN:
            # Not q=: q ranks everything and filters nothing. "should" means: match any of these.
            params[f"query[bool][should][{i}][match_phrase][{field}]"] = name
            i += 1
    response = requests.get("https://api.artic.edu/api/v1/artworks/search",
                            params=params, headers=HEADERS, timeout=10)
    response.raise_for_status()
    data = response.json()
    found = []
    for art in data["data"]:
        link = f"https://www.artic.edu/artworks/{art['id']}"
        if link in skip:
            continue
        found.append({
            "title": art["title"],
            "artist": art.get("artist_title") or "Unknown artist",
            "made_in": art.get("place_of_origin") or "unknown",
            "date": art.get("date_display") or "",
            "image": f"https://www.artic.edu/iiif/2/{art['image_id']}/full/843,/0/default.jpg" if art.get("image_id") else None,
            "link": link,
        })
    return data["pagination"]["total"], found              # (how many the museum has, the ones we show)
