# Litpax blog article packs

The website (Admin → Blog autopilot) reads `index.json` here every 6 hours and imports
any pack it has not seen. Each article is given the next free publish slot
(one a day, Mon–Sat by default, 6 a week) and goes live on its own.

## Adding a week
1. Write `pack-YYYY-wNN.json` (same shape as the existing packs).
2. Add its file name to the end of `packs` in `index.json`.
3. Commit to `main`.

## Pack format
```json
{"pack": "2026-w02", "created": "2026-12-12", "articles": [{
  "keyword": "the search phrase from the keyword plan",
  "language": "en | hi",
  "category": "Guides | Buying guides | Comparisons | हिंदी गाइड",
  "cover": "/uploads/products/<existing image>.webp",
  "slug": "lowercase-english-words",
  "title": "...", "seo_title": "max 60 chars, ends with | Litpax",
  "seo_desc": "120-155 chars", "excerpt": "1-2 sentences",
  "body_html": "<p>…</p><h2>…</h2> … (no h1, no images, links only to site pages)"
}]}
```

## Writing rules
- Naming: "48V" always means the Litpax 48V electric scooter battery. Never call a solar or inverter
  battery 48V: those are the 12.8V, 25.6V and 51.2V LiFePO₄ batteries.
- Facts about Litpax products only from the product pages (`backend/public_html/site/*.html`)
  and `backend/public_html/lpx/seed_products.json`. No invented specs, certifications,
  statistics, subsidies or laws. Never name or criticise competitor brands.
- Prices: never state a Litpax price. Typical market price ranges are allowed only with a month
  and year (e.g. "December 2026") and the note that they are a guide, not a quote, with a link to
  `/contact` for today's Litpax price (see `PRICE_NOTE` in `src/cluster_common.py`).
- Keywords come from `backend/public_html/lpx/seed_keywords.json` in week/priority order;
  skip any keyword already used in an earlier pack.
- Links: only to site paths (e.g. `/products/3-wheeler`, `/catalogue#cat-inv`, `/blog/<slug>`).
  The website removes any other link.
- 1,200–1,800 words. Answer the search in the first two short paragraphs, then go deeper; no padding or repetition.
- Easy to read: paragraphs of 2–3 sentences, an H2 every 150–250 words, bullet lists for steps and checklists, bold for the key number or answer.
- At least 2 tables (`<table>` with a header row), e.g. sizes/specs, a comparison, costs or backup hours, a do/don't or problem/cause/fix table.
- FAQ at the end: `<h2>FAQ</h2>` + 5–6 `<h3>` questions written the way people search, each answered in 1–2 plain sentences that start with the answer (yes/no, the number, or the choice).

## Keyword cluster packs (`pack-2026-c01` … `c08`)
79 articles built from the top-2000 search list, one article per group of related searches.
Source: `src/c1_erickshaw.py` … `src/c5_business_other.py` (helpers in `src/cluster_common.py`).
They are ordered so an article is published after the articles it links to.
The site publishes them at the "Articles per week / Most per day" settings (10 / 2 from DB v6).

## Update packs (`updates` in index.json)
A pack listed under `updates` (not `packs`) replaces articles that are already queued on the site but not yet
published, matched by slug. Live articles are never changed. Needs site version 1.4.0 or later.
`pack-2026-u01.json`: longer versions (1,200+ words, 2+ tables, 6 FAQs) of 20 queued cluster articles.

## Dealership city pages (`cities` in index.json)
Files listed under `cities` add or update city pages at /ev-battery-dealership/<slug> (site 1.5.0+).
Shape: see `cities-2026-wb.json`; generator `src/cities_wb.py`. Each city: slug, city, state, state_slug, tier,
seo_title (≤60, ends "| Litpax"), seo_desc (120–155), lead, local_html (h2 sections, ≥1 table, local facts only),
nearby (8–12 real nearby towns/areas), faq (3 city-specific [q, a]), banner (/uploads/dealer/*.jpg), publish_at.
Order of remaining cities: `cities-queue.json`, 15 a week. Facts: geography and well-known city roles only;
never invent statistics, dealer counts, local laws or subsidies; never name competitors.
Dealer offer to state: exclusive territory, low starting investment, high dealer margins (no figures),
training and marketing support, factory warranty support, 24×7 service helpline.
