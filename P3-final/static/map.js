// map.js: what the page does. It reads the HTML that's already there and adds a map.
// It has no data of its own: the pins come from data-lat and data-lon on each artwork card.
// If this file fails, the list, the forms and the "See on map" links still work.

// 1. Make the map. On the search page, the box has data-lat/data-lon: center on the searched place.
//    On the lesson page it doesn't: zoom to fit all the pins (step 3).
const box = document.getElementById("map");
const map = L.map("map");
L.tileLayer("https://tile.openstreetmap.org/{z}/{x}/{y}.png", {
  attribution: "&copy; OpenStreetMap contributors",          // keep this: it's the condition for free tiles
}).addTo(map);

if (box.dataset.lat) {
  const center = [Number(box.dataset.lat), Number(box.dataset.lon)];   // data-lat and data-lon arrive as text
  map.setView(center, 4);                                     // 4 = zoomed out to see the region
  L.circleMarker(center, { radius: 7, color: "#d9480f" }).addTo(map).bindPopup("You searched here");
}

// 2. One pin per place. Group the artworks first: many are all "Indonesia",
//    and pins on the same spot would hide each other.
const places = {};
for (const card of document.querySelectorAll("li[data-lat]")) {
  const key = card.dataset.lat + "," + card.dataset.lon;
  if (!places[key]) places[key] = [];
  places[key].push(card);
}

const pins = [];
for (const key in places) {
  const cards = places[key];
  const [lat, lon] = key.split(",").map(Number);

  // The popup lists the titles. textContent, not a string of HTML, so a title can't change the page.
  const popup = document.createElement("div");
  for (const card of cards) {
    const line = document.createElement("p");
    line.textContent = card.querySelector("h3").textContent;
    popup.appendChild(line);
  }

  const pin = L.marker([lat, lon]).addTo(map).bindPopup(popup);
  pins.push(pin);

  // Clicking a pin highlights its cards in the list and scrolls to the first one
  pin.on("click", () => {
    for (const other of document.querySelectorAll("li.selected")) other.classList.remove("selected");
    for (const card of cards) card.classList.add("selected");
    cards[0].scrollIntoView({ behavior: "smooth", block: "center" });
  });
}

// 3. No searched place (the lesson page): fit the map around all the pins
if (!box.dataset.lat && pins.length) {
  map.fitBounds(L.featureGroup(pins).getBounds(), { padding: [30, 30], maxZoom: 6 });
}
