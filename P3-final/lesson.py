# lesson.py: the teacher's lesson list, saved in lesson.json.
# The pattern for saved data: load -> change -> save.
import json

FILE = "lesson.json"


def load_lesson():
    """Return the saved artworks, or an empty list if nothing is saved yet."""
    try:
        with open(FILE) as f:
            return json.load(f)
    except FileNotFoundError:
        return []


def save_lesson(artworks):
    """Write the whole list back to the file."""
    with open(FILE, "w") as f:
        json.dump(artworks, f, indent=2)


def add_to_lesson(art):
    """Add one artwork (a dict with at least "link") unless it's already saved. Returns True if added."""
    artworks = load_lesson()                                  # 1. load
    if any(a["link"] == art["link"] for a in artworks):
        return False                                          # already saved: don't add it twice
    artworks.append(art)                                      # 2. change
    save_lesson(artworks)                                     # 3. save
    return True


def remove_from_lesson(link):
    artworks = load_lesson()
    artworks = [a for a in artworks if a["link"] != link]
    save_lesson(artworks)
