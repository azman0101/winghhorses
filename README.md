# Wingh Horses — static site

Static rebuild of [winghhorses.com](https://www.winghhorses.com) (Squarespace), hosted on GitHub Pages.

- `build.py` — generator with all the content (texts, prices, trek dates, coordinates). Standard library only.
- `site/` — the generated site, deployed by `.github/workflows/static.yml` on every push to `main`.

```bash
python3 build.py                              # regenerate site/
python3 -m http.server -d site 8000           # preview at http://localhost:8000
```

To change a price, a text or a trek date, edit the data at the top of `build.py` (`RIDES`, `TREKS`, `SHOOTS`, `JOURNEYS`, `STAYS`, `HORSES`, `FAQ`), then run the build again.
Past trek dates are hidden automatically in the browser (`end` field).

## Changes compared to the Squarespace site

**Feedback addressed**
- *"Three days trek" section*: the empty-table background is replaced by a photo of riders crossing a river (`trek-grand`), with a dark gradient, the trek details and a larger photo card.
- *Maps*: every map now has a **pin** (in the Squarespace version, the markers all pointed to New York, so no pin showed). Each map shows the **precise GPS coordinates** (decimal + degrees/minutes/seconds), a **Copy** button and links to Directions / Google Maps / Apple Maps / Waze. The ranch map appears on the home page, the contact page and in the footer, and the FAQ gives the coordinates too.
- *FAQ*: accordion with tight spacing; white cards with a border on a sand background (clear contrast); questions in bold heading type, answers in lighter grey body text; new question "Where exactly is the ranch?".

**Other fixes**
- "Add to cart" (Squarespace cart) → **Book** buttons that open the booking form with the experience pre-selected; the form builds a **WhatsApp** message (no backend needed).
- Internal note shown on the site, "(confirm breakfast inclusion)", removed.
- Typos: "Every trail tell" → "tells", "How I can reach" → "How can I reach", "My story start" → "started", "drive to from", "Free Places to book" → "Places available", etc.
- New "Stay" link in the menu (the accommodation page was only reachable through "Check more").
- Duplicated texts on the Photoshoot page removed; mobile menu, SEO metadata (Open Graph, JSON-LD LocalBusiness + FAQPage), 404 page.
- Images converted to WebP (≈4.8 MB in total); hero video re-encoded as a 30 s muted loop (2.3 MB).

## To check with the owner
- **Coordinates**: the ranch uses the location saved in the Squarespace settings (`30.703664, -9.848319`). For the accommodations, the positions are the map centres saved in Squarespace, so they are approximate.
- **Full-day ride**: "Included" now reads "tea break and lunch". Add breakfast if it is included.
- **Blog** not carried over: the 4 posts were placeholder text ("It All Begins Here", dated 2019).
- The booking form sends to WhatsApp **+212 785 644 200**. No email address is shown on the site.
