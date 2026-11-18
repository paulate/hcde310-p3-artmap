# AI use: P1 (Paula's example)

## Stage

My AI use followed the stage listed at the top of the assignment: Stage 4 (for P1: AI for brainstorming after my own first round, and for reading API docs; everything else AI off).

## Tool

Claude Code (Claude Opus 5.5), Nov 15. The AI asked questions and pointed out gaps; I wrote every section of the concept myself. The AI formatted things and also created this ai_use.md . 

## What the AI wrote or generated, and where

- **One API call to check the docs** (`api.artic.edu/api/v1/artworks/search?q=venice`, fields `place_of_origin`, `subject_titles`, `latitude`/`longitude`). What it found is summarized in the Data section of `p1.md`.
- **"Notes for P2 (from the AI review)"** at the end of `p1.md`: the AI's questions, kept as a list, separate from my writing.
- **Assembling `p1.md`:** the AI put my answers into the file, unchanged. Concept B's short summary is the AI's wording of what I said.
- Everything else in `p1.md` (audience, value, flow, states, AI note, sketch) is mine.

## Transcript

The full exchange, in order, word for word, from my first P1 message to the end of P1. The AI's one API call is noted where it happened.

---

**Me:** Let's fill out a P1 together. Here's my idea: put Artic catalog on a map, based on where the art was made, or the location depicted in the artwork. Please guide me through filling out P1.

**AI:** I'll work with you the way P1 allows at Stage 4: AI helps with brainstorming *after your own first round*, and with reading API docs. The writing is yours. So I'll ask questions and point out gaps, but I won't write the sections for you. That's also what your students will experience.

Two things to know before we start:

**1. The Art Institute API isn't allowed as a project data source.** The project brief says the two outside resources must be "APIs or datasets that are not api.artic.edu". If this concept is going to be a real P1, it would need a different collection: for example the Met, Harvard Art Museums, or the Cleveland Museum of Art, all of which have open APIs. If it's meant as a class example, the museum API is fine, and we just note that.

**2. P1 asks for three distinct concepts,** not three versions of one. This map idea is concept 1. We'll need two more different ideas later.

For the data side, which is allowed: the museum's API has a `place_of_origin` field (for example "Paris" or "Japan"). That covers "where the art was made", but not as map coordinates. **"The location depicted" isn't a field at all.** It would have to come from titles, subject tags or descriptions, which is much messier. And turning a place name into a point on a map needs a second service, such as Nominatim, a free geocoding service that's on the PythonAnywhere allowlist.

Let's start with concept 1, one section at a time. The first section is **who it's for and what value it adds**:

1. **Who exactly would use this map?** Not "art lovers": picture one specific person and the situation they're in when they open it.
2. **What can they do with it that they can't do now?** The museum website already lets you filter by place. What does seeing it on a map give them?
3. **Made, or depicted?** Which one matters more to that person, and why?

Write a rough answer to those three, even a sentence each, and I'll ask about what's missing.

---

**Me:** 1 and 2: yes but i'm the teacher and i'm not going to spend time on 3 distinct concepts and I actually WANT to use an API that I don't want students to use.

So concept 1:

1. I see why this is not super useful as a framing. I just want a fun little app. Let's say, geography teachers who want to combine art into their lesson about a particular place.
2. It would be interesting to have artwork about a place, rather than made at a place. Seeing it on a map can show you the density of interest in locations from artic's collection.
3. Depicted for this use case, though made would be an fun option too.

**AI:** That works. One concept, with the museum API, as your own example. I'll keep guiding the same way.

**Feedback on what you wrote:**
- **Audience:** "geography teachers combining art with a lesson about a place" is a good start. To make it sharper: what grade level, and what moment? For example, "a middle-school teacher planning Friday's lesson on Kenya, looking for 3 images to put on a slide." The moment tells you what the key screen has to do.
- **Value: you've named two different ones.**
  - **(a)** Find artwork *about* a place for a lesson.
  - **(b)** See where the collection's interest is concentrated.

  (a) is what the teacher needs. (b) is a different, quite interesting question: whose places does a Chicago museum depict, and whose does it leave out? That's a design and critique angle more than a teacher's need. Decide which is the main value and which is a secondary view, or a different audience entirely.
- **Depicted over made:** that fits the teacher. But it's the hard one for data, so let me check what the API actually gives you. Reading docs is allowed at this stage.

*[The AI ran one API call: a search for "venice" on api.artic.edu, asking for the fields id, title, place_of_origin, subject_titles, term_titles, classification_title, latitude, longitude and latlon.]*

**AI:** The docs check helped. Here's what's there:

- **`subject_titles`** often includes the depicted place, for example `"Venice, Italy"`. That's your "depicted" data, mixed in with other subjects like "churches" and "boats". You'd have to pick out which tags are places.
- **`place_of_origin`** is where it was made.
- **The second result is a nice example for your story:** *Venice, Palazzo Dario*, made in **France**, depicting **Venice**. That's the made/depicted difference in one artwork.
- **`latitude` and `longitude` fields exist but were empty** in these results, so you'd still need a geocoder (Nominatim) to turn "Venice, Italy" into a point on the map.

So the data fits, with two pieces of work: picking out the place tags, and geocoding them. That's your **data source** line for P1.

**Next section: the key moment and the user flow.**

1. **The key moment:** what's the one screen your teacher sees that makes them go "oh, useful"? Sketch it on paper, roughly. Is it a world map full of dots, a map zoomed to one country, or a list of artworks next to a map?
2. **The flow:** how does the teacher get there? Does it start with typing a place ("Kenya"), clicking on the map, or something else? Then what? List 3–5 steps.
3. **The three states:**
   - **Empty:** the place has no artworks.
   - **Error:** the museum API or the geocoder is down.
   - **Loading:** geocoding many places can be slow.

   What does the teacher see in each?

Sketch or list your answers, and I'll ask about what's missing.

---

**Me:** good learning here: i don't want to grade too hard on value. it could be for either a or b. I guess b would be more for a different audience. so I would say, for B, the audience is an art studies major who wants to demonstrate bias in art collections or what is "valuable" art. for this, both made and depicted are good options

**AI:** Those two takeaways are worth keeping.

**1. A grading takeaway.** Students will often name a value that fits two audiences. That's fine at P1. What matters is that they *notice* the two and can say who each one is for. P1 gives 6 points for "3 distinct concepts, each with audience, value and a depth item". Being lenient on value fits P1's purpose, which is ideation. P2 is where value gets sharpened. Do you want me to add this as a P1 grading note in `questions_and_decisions.md`?

**2. You just made two concepts.** A and B share data but differ in **who it's for and what they do with it**. That's what "distinct concepts" means. A student who did this would be on track. The difference changes the key screen:
- **A, the teacher:** starts from **one place** and wants **a few good images** about it. A map zoomed in, plus a short list.
- **B, the art studies major:** starts from **the whole collection** and wants **a pattern**: where the dots pile up, where they're missing. A world map of density, ideally with a **made vs. depicted toggle**, maybe counts per region to cite in a paper.

**One question for B, since "bias" is the claim:** a map of raw counts mostly shows how big the collection is in each area. What would make it *evidence*? Comparing made vs. depicted for the same region? Looking at it over time (by acquisition date)? You don't need to solve this now; it's the kind of note P2 refines.

**Back to the key moment and flow.** Pick A or B for this pass, then:
1. **Sketch the key screen**
2. **List 3–5 steps** to reach it
3. **Write what the empty, error and loading states show**

---

**Me:** A

**AI:** A it is: the geography teacher. Your turn to draft. Here are the questions to answer, for A specifically:

**1. Key screen.** Picture the teacher about to make Friday's slide about Kenya. What's on the screen when they get what they came for?
- Is the map the main thing, or the list of artworks?
- What does each artwork show: an image, a title, a date, "made in"?
- Can they tell at a glance that an artwork is *about* Kenya, not just *made* there?

**2. Flow, 3–5 steps.** Start from "the teacher opens the app".
- How do they say which place: type it, click the map, or pick from a list?
- What happens after they choose? Do they go straight to artworks, or zoom the map first?
- What's the last step: save, copy an image link, open it on the museum's site?

**3. States**
- **Empty:** they search "Tuvalu" and nothing in the collection depicts it. What do they see, and what can they do next? A nearby place? Similar subjects?
- **Error:** the museum API or the geocoder doesn't answer.
- **Loading:** dozens of place names are being geocoded. What's on screen while they wait?

Rough is fine: a sentence or a few words each, and a paper sketch for #1. Send it when you have it, and I'll point out what's missing, the way the AI would for a student at this stage.

---

**Me:** Flow: 1. Type location in search bar. 2. Loading screen: finding sites... 3. Map zooms to location, and panel opens up with search results (image gallery, sorted by distance from pinpointed location). 4. Teacher can browse through search results, zoom in and out of the map to change the distance of the search. 5. Teacher can click on artwork and it brings to the artic page.

States:

1. No results within [x] km of [y]. Zoom out to nearest result (button).
2. Error: Something's down 😞 Please try again in a few minutes.
3. Loading: artworks populate, but a pulsing loading indicator at the top left near the title shows that the thing is still working. if all results have loaded, it will stop pulsing and say done loading.

**AI:** That's a solid draft. The flow has a clear beginning and end, and the empty state gives the teacher something to do next, which many students miss. Here's what I'd push on, the way the AI would at this stage.

**Flow**
- **Step 1, ambiguous places:** what happens with "Georgia" (the country or the US state?), "Paris" (France or Texas?), or a typo? Does the teacher pick from suggestions, or does the app guess?
- **Step 3, "sorted by distance":** check this against the data. The tags are names at different levels: "Venice, Italy" is a city, "Italy" is a whole country. A geocoder turns "Italy" into one point in the middle of the country. So an artwork tagged only "Italy" might sort as farther from Rome than one tagged "Venice". What should a country-level artwork do in a distance sort?
- **Steps 3–4, how the search works:** the museum API searches by *words*, not by *location*. "Everything within 200 km of Nairobi" can't come straight from the API. You'd need your own list of place tags with coordinates, saved and reused. That's actually a good fit for the P3 "saved data" requirement (a JSON file of place → coordinates). Worth one line in your flow notes.
- **Step 4, zoom changes the search distance:** a nice idea. Does the panel update as they zoom, or only when they press "search this area"? Updating constantly can feel jumpy and slow.

**States**
- **Empty:** good. "Zoom out to nearest result" is exactly the next step a teacher needs.
- **Error:** *which* thing is down changes what's still possible. If the geocoder is down but the museum isn't, could you still show a plain list without the map? Also, the 😞 is fine with text next to it, but don't let the emoji carry the meaning alone (your Class 15 accessibility point).
- **Loading:** showing results as they arrive is a good choice. For accessibility, the pulse is visual only. Does "Done loading" also get announced to a screen reader?

**Still missing for P1**
- **Depth item:** which one? From your flow, it's the "small bits of JavaScript" map (Leaflet), since the zoom and pan need it.
- **Data source line:** you have it from the docs check: `subject_titles` for depicted, `place_of_origin` for made, and Nominatim for coordinates.
- **The AI note:** one sentence on what AI would be good and bad at in building this.
- **The sketch** of the key screen.

The AI note is the one P1 asks every student for, and it's a nice one to write yourself. What do you think AI would be good at here, and where would it get things wrong?

---

**Me:** The AI would be good at predicting how the API woudl behave, but would be bad at predicting what the user wants. Some basic best practices it could cover, but the AI itself wouldn't bring the perspective of a human trying to use it or be able to test it in the same way a human would.

**AI:** That's a reasonable start. The second half is the stronger part: AI doesn't bring the perspective of someone trying to use it, and it can't test it the way a person can. That's the core of Class 15.

Two pushes, the kind I'd give a student:

**1. Make it specific to this app.** As written, it could describe any project. P1's 2 points are for an AI note about *this* concept. Something from your own flow would make it concrete. For example: would AI notice that "Italy" lands as one point in the middle of the country and throws off your distance sort? Would it know whether a teacher wants art *about* Kenya or art *made* there?

**2. Check the first claim against what we just saw.** "Good at predicting how the API would behave" is half true. AI is good at writing the code to call an API once it knows the fields. But it often *guesses* fields that sound right. The `latitude` and `longitude` fields we found exist but were empty. An AI would likely write code that relies on them, and you'd only find out by running it. What we did (reading the docs, then trying a real call) is the part AI doesn't replace.

The one-sentence version could combine both. Try writing it yourself, specific to the map.

After that, the only piece left is **the sketch of the key screen**. Then you'd have a complete concept: audience, value, data, depth item, flow, states and the AI note.

---

**Me:** > ould AI notice that "Italy" lands as one point in the middle of the country and throws off your distance sort?

AI did notice this. You noticed this.

Anyway, here's my take:
The AI would use its "knowledge" to predict how the API would behave, and would have better knowledge about the parameters of the artic api that could help me build the app, but might miss something from actually running the query if not asked. The AI could cover basic best practices (search when moved is easier than always changing when moved), but the AI itself wouldn't bring the full context of a teacher coming to this app the same way a human would. For example, a map result might show artwork in the area of Jakarta, but only a real human testing the app could say, yes, this fits my needs, or no, I want to filter this more by artwork of Jakarta by Indonesians, rather than by Dutch. Or, a human would have to check that artwork for Batavia is also included in searches for Jakarta. Sketch is included in the drafts in Prof P1 folder

*[The AI looked for the drafts/Prof P1 folder and opened sketch.png.]*

**AI:** You're right, and that's a good catch. I did notice the "Italy" problem, because I'd just run a real query and looked at the results. So the line isn't "AI can't notice data problems". It's what you wrote: AI notices them **when it actually runs the query**, and misses them when it answers from memory. Your note says that, so it's better than my framing.

**Your AI note is now strong.** It's specific to this app, and the Jakarta/Batavia example is excellent. Batavia was the colonial-era name for Jakarta, so whether the search finds it depends on knowing history the API doesn't hold. "Art of Jakarta by Indonesians rather than by Dutch artists" is exactly the kind of need only a real teacher would raise. It also ties straight back to concept B (collection bias). If you use this as a model for students, it's longer than P1's "one sentence". You could trim it, or keep it long to show what a thoughtful note looks like.

**The sketch reads clearly.** The gallery is on the left, each artwork labelled with its distance, and the map with the search bar is on the right. The underlined words ("depicting", "Jakarta", "distance", "2000 km") read as things the teacher can change, which is a nice way to show controls in a sketch. Things to note for P2:
- **"Depicting" underlined suggests a made/depicted toggle.** That's a good place for it.
- **"Sorted by distance" underlined suggests other sorts.** By date? By relevance?
- **Distances like 1, 2 and 10 km are optimistic.** With city-level tags, every artwork tagged "Jakarta" lands on the *same* point at 0 km. Many results will tie, so you'll need a tie-breaker.
- **The map shows thumbnails, not pins.** That looks great when zoomed in, but with 96 results zoomed out they'll pile up. Do they group into clusters?

**Your P1 for concept A is complete:** audience, value, data source, depth item, flow, states, AI note and sketch. P1 would also want concepts B and C, but you've chosen to skip that.

## Reflection

The AI is roleplaying as a tutor as I am roleplaying a student, and it seems to sometimes be giving dumbed-down versions of what it actually is capable of. But it's overall helpful in pushing me to complete the assignment, and sometimes giving useful feedback about how my arguments could be stronger. However when I asked it to create ai_use.md it summarized and truncated parts of the transcript. That's unfortunate. I made the AI redo it with the entire transcript so now you can see my teacher comments as well. 
