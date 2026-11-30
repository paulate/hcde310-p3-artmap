// map.js: what the page does. It reads the HTML that's already there and adds a map.

// 1. Make the map, centered on the place the teacher searched for
const box = document.getElementById("map");
const center = [Number(box.dataset.lat), Number(box.dataset.lon)];   // data-lat and data-lon arrive as text

const map = L.map("map").setView(center, 5);                 // 5 = zoomed out to see the region
L.tileLayer("https://tile.openstreetmap.org/{z}/{x}/{y}.png", {
  attribution: "&copy; OpenStreetMap contributors",          // keep this: it's the condition for free tiles
}).addTo(map);

// 2. Show the search: a dot for the place, and a circle for "within 2000 km"
L.circleMarker(center, { radius: 6, color: "#d9480f" }).addTo(map);
L.circle(center, { radius: Number(box.dataset.radiusKm) * 1000, fill: false, color: "#d9480f", weight: 1 }).addTo(map);

// 3. One pin per place. Group the artworks first: three of them are all "Jakarta",
//    and three pins on the same spot would hide each other.
const places = {};
for (const card of document.querySelectorAll("li[data-lat]")) {
  const key = card.dataset.lat + "," + card.dataset.lon;
  if (!places[key]) places[key] = [];
  places[key].push(card);
}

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

  // Clicking a pin highlights its cards in the list and scrolls to the first one
  pin.on("click", () => {
    for (const other of document.querySelectorAll("li.selected")) other.classList.remove("selected");
    for (const card of cards) card.classList.add("selected");
    cards[0].scrollIntoView({ behavior: "smooth", block: "center" });
  });
}
