# Flow diagram: search for a place, save an artwork

The flow a teacher does: search "Jakarta", then save one artwork to the lesson.
Each arrow is labeled with the variable that carries the data. Dashed arrows (`- - ->`) are what happens when something goes wrong.

```
 Teacher types "Jakarta", clicks Find art
        |
        |  typed  ("Jakarta")
        v
 /search route  (app.py)
        |
        |  typed
        v
 find_place(typed)  (places.py) ----- checks first ----->  places.json
        |                         <---- places (dict) ---    (saved place lookups)
        |  (not saved yet: asks Nominatim, then saves the answer to places.json)
        |
        |- - - None (not found) - - ->  "We couldn't find "Jakarta". Check the spelling..."
        |- - - RequestException - - - ->  "Something's down. Please try again..."
        |
        |  here  {"name": "Special Capital Region of Jakarta", "country": "Indonesia", ...}
        v
 artworks_about([typed, here["name"]])  (museum.py)  -> Art Institute API
        |
        |  city  (total, list of artworks: title, artist, made_in, date, image, link)
        v
 artworks_about([here["country"]], skip=links already in city)  (museum.py)  -> Art Institute API again
        |
        |  wider  (total, list of artworks)
        v
 add_pins(all the artworks)  (app.py)  ->  find_place(art["made_in"]) for each one (places.py, saved in places.json)
        |
        |  each artwork gets lat, lon, distance_km  (or None: no pin, the card still shows)
        v
 index.html: "Jakarta: 2 artworks", then "More from Indonesia: ... artworks", each with "Save to my lesson"
        |
        |  teacher clicks Save:  form fields title, artist, made_in, date, image, link, lat, lon
        v
 /save route  (app.py)  ->  add_to_lesson(art)  (lesson.py)
        |
        |  1. load:    artworks = load_lesson()     <----  lesson.json  (no file yet -> [])
        |  2. change:  artworks.append(art)  (skip if the link is already saved)
        |  3. save:    save_lesson(artworks)       ---->  lesson.json
        |
        |  redirect to /lesson
        v
 lesson.html: "My lesson", the saved artworks and a map of their pins  (artworks = load_lesson())
```

Things to ask about this diagram (CC2-style):
- Where does the `here` arrow happen in the code? What's in it?
- What happens if `lesson.json` doesn't exist yet?
- What happens if the teacher clicks Save twice on the same artwork?
- What does the user see if Nominatim is down?
