# test_app.py: checks for Art About a Place. Run with: python3 -m pytest
# These tests never call the real APIs: they swap in fake answers (monkeypatch),
# so they're fast, and they work with no wifi.
import requests

import app as artmap
import lesson

FAKE_ART = {"title": "Javanese Shadow Puppet", "artist": "Unknown artist", "made_in": "Indonesia", "date": "1900",
            "image": None, "link": "https://www.artic.edu/artworks/1"}


def client():
    artmap.app.config["TESTING"] = True
    return artmap.app.test_client()


def use_temp_lesson(monkeypatch, tmp_path):
    """Save the lesson in a temporary file, so tests don't touch the real lesson.json."""
    monkeypatch.setattr(lesson, "FILE", str(tmp_path / "lesson.json"))


# Check 1: searching for nothing shows a message, not an error page.
def test_empty_search_shows_message(monkeypatch, tmp_path):
    use_temp_lesson(monkeypatch, tmp_path)
    page = client().get("/search?place=").get_data(as_text=True)
    assert "Type a place to search." in page


# Check 2 (failure case): a place that doesn't exist shows a friendly message.
def test_unknown_place(monkeypatch, tmp_path):
    use_temp_lesson(monkeypatch, tmp_path)
    monkeypatch.setattr(artmap, "find_place", lambda name: None)
    page = client().get("/search?place=Xyzzyville").get_data(as_text=True)
    assert "Check the spelling" in page   # (Jinja turns the apostrophe in "couldn't" into &#39;)


# Check 3 (failure case): if an API is down, the user sees a message instead of a crash.
def test_api_down(monkeypatch, tmp_path):
    use_temp_lesson(monkeypatch, tmp_path)
    def broken(name):
        raise requests.ConnectionError("no wifi")
    monkeypatch.setattr(artmap, "find_place", broken)
    page = client().get("/search?place=Jakarta").get_data(as_text=True)
    assert "Please try again" in page


# Check 4: art from the city, then more from its country (without repeating the city's art).
def test_city_then_country(monkeypatch, tmp_path):
    use_temp_lesson(monkeypatch, tmp_path)
    monkeypatch.setattr(artmap, "find_place", lambda name: {"name": "Bandung", "country": "Indonesia", "kind": "city"})
    def fake_museum(names, skip=()):
        if "Indonesia" in names:
            return 1, [FAKE_ART]
        return 0, []                                   # nothing about Bandung itself
    monkeypatch.setattr(artmap, "artworks_about", fake_museum)
    page = client().get("/search?place=Bandung").get_data(as_text=True)
    assert "No artworks connected to Bandung" in page
    assert "More from Indonesia" in page
    assert "Javanese Shadow Puppet" in page


# Check 5 (saved data): save an artwork, then read it back, and saving twice doesn't duplicate it.
def test_save_and_read_back(monkeypatch, tmp_path):
    use_temp_lesson(monkeypatch, tmp_path)
    assert lesson.load_lesson() == []                 # no file yet -> empty list
    assert lesson.add_to_lesson(FAKE_ART) is True
    assert lesson.add_to_lesson(FAKE_ART) is False    # already saved
    assert lesson.load_lesson() == [FAKE_ART]


# Check 6: the lesson page shows what was saved.
def test_lesson_page_shows_saved(monkeypatch, tmp_path):
    use_temp_lesson(monkeypatch, tmp_path)
    c = client()
    c.post("/save", data={k: v or "" for k, v in FAKE_ART.items()})
    page = c.get("/lesson").get_data(as_text=True)
    assert "Javanese Shadow Puppet" in page
