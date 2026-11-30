# UI lesson: from sketch to page (Art on the Map)

Four stages of the same screen, starting from a P1 sketch:

1. **Sketch:** `sketch.png` (gallery sorted by distance on the left, search bar and map on the right).
2. **Plain HTML:** `step1_html/index.html`. No CSS, no JavaScript. Every part of the sketch is there, in reading order: title, summary line, search, results. The map is a "See on map" link per artwork (the no-JavaScript version from the Small bits of JavaScript reference).
3. **Layout + JavaScript:** `step2_layout/`. The HTML is the same as step 1 plus the lines marked `NEW` (a stylesheet link, Leaflet's two lines, an empty `#map` box, `data-lat`/`data-lon` on each result, and a script tag). `style.css` only does layout: where things go and how big they are. `map.js` adds the Leaflet map.
4. **Styled:** `step3_styled/`. Same HTML and `map.js` as step 2. Only `style.css` changed: it adds fonts, colors, spacing, rounded corners and shadows.

To open: double-click either `index.html`. No server or Flask needed. Static pages with sample data, so nothing depends on the APIs working in class.

## Who does what

| | Runs in | Job | In the art map |
|---|---|---|---|
| **HTML** (Flask templates) | browser | What's on the page. Templates are HTML with gaps that Python fills in. | The list of artworks, the search form |
| **CSS** | browser | How it looks and where things sit | Cards, two columns, the map on the right |
| **JS** | browser | What changes without reloading the page | The Leaflet map, pins, clicking a pin |
| **Python** (Flask) | server (your laptop) | Which page each URL gets, handling forms, calling APIs, saving and loading data, keeping secrets | The `/search` route, museum and Nominatim calls, `lesson.json` |

**JS or Python?** Both can handle forms, call APIs and save data. The difference is where the code runs.

| | Python (on the server) | JS (in each person's browser) |
|---|---|---|
| **Forms** | The form submits, the page reloads, Python reads it and sends a new page. Works with no JS. | Can check input and update part of the page without a reload. Python must still check: people can turn JS off. |
| **APIs** | The key stays hidden. Results can be saved to a JSON file and cleaned up first. | Anyone can read the code, so the key isn't secret. Every visitor calls the API. Some APIs block browser calls (CORS). |
| **Saving data** | A JSON file on the server: everyone sees the same data. | `localStorage`: only that person, in that browser. |

Rule of thumb: Python owns the data and the secrets; JS owns what happens on the page right now. When JS needs data, it asks Python (`fetch` to a Flask route). In this class, JS and CSS are optional: every project works with just HTML and Python.

## What to look for

**Sketch to HTML**
- Each part of the sketch becomes an HTML element: a heading, a line of text, a form, a list.
- The search box comes first in the HTML even though it's on the right in the sketch. The order in the HTML is the order for a screen reader and on a phone.
- It's plain, but it works: you can read it, search, and follow links. Get here before styling.
- `step1_html/index_jinja.html` is the same page as a Flask (Jinja) template, for reading. The nine `<li>` blocks are one `{% for %}` loop, and "Jakarta", "9" and "2000" are variables. The comment at the top shows the `render_template` call and what one artwork looks like.

**HTML to layout**
- Compare `step1_html/index.html` and `step2_layout/index.html`: the content is the same. Only the lines marked `NEW` were added.
- To see CSS without JavaScript, comment out `<script src="map.js">` and refresh.
- In `step2_layout/style.css`, part 1 puts the map on the right and part 3 turns the list into a grid. Part 4: narrow the window and the map moves on top.
- It already matches the sketch. Layout is what turns the list into the sketch; the rest is look.

**Layout to styled**
- Compare the two `style.css` files: step 3 keeps every layout rule and adds the look (font, colors, rounded search bar, card backgrounds and shadows, cropped images that line up).
- The HTML and JavaScript didn't change at all.

**CSS to JavaScript**
- `map.js` has no data of its own: it reads `data-lat` and `data-lon` from the HTML. If JavaScript fails, the list and the "See on map" links still work.
- Three artworks share the Jakarta pin, so they're grouped into one pin whose popup lists all three.
- Click a pin: its cards get an outline and the list scrolls to them.
- The popup uses `textContent`, not a string of HTML, so a title can't change the page.

## About the data

- Nine real artworks from the Art Institute of Chicago API, found by place names near Jakarta. Images load from artic.edu.
- Each artwork's place name was looked up with Nominatim (OpenStreetMap's geocoder), which gives one point per name. For a city that's close enough. For "Java", "Sumatra", "Bali" and "Malaysia" it's the middle of a whole island, province or country, so those distances are rough.
- Nominatim knows old names too: "Batavia" comes back as Jakarta.
- The search form doesn't search: this is a static page. In a Flask app, the form goes to a `/search` route and the list comes from a Jinja loop.
