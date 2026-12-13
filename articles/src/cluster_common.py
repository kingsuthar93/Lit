"""Shared helpers for the topic-cluster article packs (Dec 2026).

Market price ranges below come from public listings on Indian B2B marketplaces and retailer
price guides checked on 13-14 December 2026. They are market ranges, not Litpax prices.
"""
import json, os, re

COVER = {
    'erick': '/uploads/products/51-2v-e-rickshaw-battery.webp',
    'erick60': '/uploads/products/60v-e-rickshaw-battery.webp',
    'scoot48': '/uploads/products/48v-electric-bike-battery.webp',
    'scoot60': '/uploads/products/60v-electric-bike-battery.webp',
    'scoot74': '/uploads/products/74v-electric-bike-battery.webp',
    'inv12': '/uploads/products/12-8v-12v-inverter-battery.webp',
    'inv25': '/uploads/products/25-6v-24v-inverter-battery.webp',
    'inv51': '/uploads/products/51-2v-48v-inverter-battery.webp',
    'inv': '/uploads/products/cat-inv.webp',
    'port': '/uploads/products/portable-inverter-1000w.webp',
    'bank': '/uploads/products/311wh-portable-power-bank.webp',
    'cycle': '/uploads/products/cat-cycle.webp',
    'med': '/uploads/products/cat-med.webp',
    'emob': '/uploads/products/cat-emob.webp',
    '3w': '/uploads/products/cat-3w.webp',
}

PRICE_NOTE = ('<p><em>Price ranges are typical listings seen in India in December 2026, including '
              'different brands, cells and warranties. They are a guide, not a quote, and change with cell prices. '
              'For today\'s Litpax price, <a href="/contact">send an enquiry</a> or call the number at the top of this page.</em></p>')

CTA = {
    'erick': '<p>Need a 51.2V or 60V e-rickshaw battery? See the <a href="/products/3-wheeler">Litpax e-rickshaw range</a> or <a href="/contact">ask for a quote</a>.</p>',
    'scoot': '<p>Replacing a scooter battery? See the <a href="/products/e-mobility">Litpax 48V, 60V and 74V packs</a> or <a href="/contact">ask for a quote</a>.</p>',
    'inv': '<p>Looking for a home or solar battery? See the <a href="/catalogue#cat-inv">Litpax 12.8V, 25.6V and 51.2V LiFePO₄ batteries</a> or <a href="/contact">ask for a quote</a>.</p>',
    'port': '<p>See the <a href="/products/portable">Litpax portable power range</a> or <a href="/contact">ask us what size you need</a>.</p>',
    'svc': '<p>Already own a Litpax battery? Our <a href="/service">service team</a> handles warranty claims and checks on the phone, 24×7.</p>',
    'dealer': '<p>Want to sell Litpax batteries? <a href="/dealers">Apply to become a dealer</a>.</p>',
    'gen': '<p>Browse the <a href="/catalogue">full Litpax catalogue</a> or <a href="/contact">tell us what you need to power</a>.</p>',
}


def faq(*qa):
    out = '<h2>FAQ</h2>'
    for q, a in qa:
        out += f'<h3>{q}</h3><p>{a}</p>'
    return out


def table(head, rows):
    h = ''.join(f'<th>{x}</th>' for x in head)
    b = ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows)
    return f'<table><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table>'


def art(keyword, slug, title, seo_title, seo_desc, excerpt, body, cover='gen', category='Guides', language='en', also=()):
    assert len(seo_title) <= 62, (slug, len(seo_title))
    assert 100 <= len(seo_desc) <= 170, (slug, len(seo_desc))
    assert '<h1' not in body
    assert not re.search(r'href="https?://', body), slug
    return dict(keyword=keyword, language=language, category=category, cover=COVER.get(cover, COVER['3w']),
                slug=slug, title=title, seo_title=seo_title, seo_desc=seo_desc, excerpt=excerpt,
                body_html=body.strip(), also=list(also))


def words(html):
    return len(re.sub(r'<[^>]+>', ' ', html).split())
