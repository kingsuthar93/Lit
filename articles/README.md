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
  and `backend/public_html/lpx/seed_products.json`. No rupee prices, no invented specs,
  certifications, statistics, subsidies or laws. Never name or criticise competitor brands.
- Keywords come from `backend/public_html/lpx/seed_keywords.json` in week/priority order;
  skip any keyword already used in an earlier pack.
- Links: only to site paths (e.g. `/products/3-wheeler`, `/catalogue#cat-inv`, `/blog/<slug>`).
  The website removes any other link.
- 600–1,000 words, short paragraphs, H2 sections, one table or list, an FAQ (`<h2>FAQ</h2>` + 3 `<h3>` questions).
