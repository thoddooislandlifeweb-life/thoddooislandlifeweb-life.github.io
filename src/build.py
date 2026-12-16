#!/usr/bin/env python3
"""Builds the Thoddoo Island Life pages.

Every page shares one header, footer and SEO block. Page content lives in
src/parts/*.html. Edit those, then run:  python3 src/build.py
The finished pages, sitemap.xml and robots.txt are written to the repo root.
"""
import html
import json
import re
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PARTS = ROOT / "src" / "parts"

# ---- Change this when the site gets its own domain (keep the trailing slash) ----
SITE_URL = "https://www.thoddooislandlife.com/"

# ---- Google Search Console: paste the code from the "HTML tag" verification method ----
#      (only the content="..." value), then rebuild. Leave empty if you verify by DNS.
GOOGLE_SITE_VERIFICATION = ""
# ---- Bing Webmaster Tools (also feeds Yahoo, DuckDuckGo, ChatGPT search, Copilot): content of the msvalidate.01 tag ----
BING_SITE_VERIFICATION = ""
# ---- Yandex Webmaster (Russian-speaking travellers): content of the yandex-verification tag ----
YANDEX_VERIFICATION = ""
# ---- IndexNow key: lets Bing, Yandex and others re-crawl pages minutes after you publish (see README) ----
INDEXNOW_KEY = "59c3b64dc98dcb9915376fa945d67eeb"
# ---- Google Analytics 4 measurement ID, e.g. "G-ABC123XYZ". Loads only after cookie consent. ----
GA4_ID = ""

NAME = "Thoddoo Island Life"
BOOKING_URL = "https://www.booking.com/hotel/mv/thoddoo-island-life.html"
TRIPADVISOR_URL = "https://www.tripadvisor.com/Hotel_Review-g6487172-d23182671-Reviews-Thoddoo_Island_Life-Thoddoo.html"
INSTAGRAM_URL = "https://www.instagram.com/thoddooislandlife/"
FACEBOOK_URL = "https://www.facebook.com/Experience.the.local.life/"
PHONE = "+960 974 8788"
MAP_URL = "https://maps.google.com/maps?q=Thoddoo%20Island%20Life%2C%20Thoddoo%2C%20Maldives"
ADDRESS = {
    "@type": "PostalAddress",
    "streetAddress": "Sabudheleemage, Dhilbahaaru Magu",
    "addressLocality": "Thoddoo",
    "addressRegion": "Alif Alif Atoll",
    "postalCode": "09010",
    "addressCountry": "MV",
}

NAV = [
    ("index.html", "Home"),
    ("rooms.html", "Rooms"),
    ("dining.html", "Dining"),
    ("beach-dinner.html", "Beach dinner"),
    ("thoddoo.html", "Thoddoo"),
    ("plan.html", "Plan your trip"),
    ("gallery.html", "Gallery"),
    ("contact.html", "Contact"),
]

PAGES = [
    {
        "file": "index.html",
        "title": "Thoddoo Island Life | Boutique Guesthouse on Thoddoo, Maldives",
        "description": "Boutique garden guesthouse on Thoddoo, Maldives, rated 9.0 on Booking.com and 4.9 on Google. Garden and balcony rooms, island breakfast, near the bikini beach.",
        "keywords": "Thoddoo Island Life, Thoddoo guesthouse, guesthouse Thoddoo Maldives, where to stay in Thoddoo, Thoddoo hotel, boutique guesthouse Maldives, local island Maldives, Maldives on a budget, affordable Maldives holiday 2027, Maldives guesthouse near bikini beach, Thoddoo bikini beach, Alif Alif Atoll guesthouse, North Ari Atoll, Maldives honeymoon budget, Maldives family holiday, book direct Maldives",
        "image": "assets/new/frontage.jpg",
        "parts": ["hero", "welcome", "hosts", "three-reasons", "rooms-teaser", "island-banner", "exp-teaser", "reviews"],
    },
    {
        "file": "rooms.html",
        "title": "Rooms | Thoddoo Island Life Guesthouse, Maldives",
        "description": "Three room types at Thoddoo Island Life: deluxe double with garden terrace, room with balcony and a family room. Air conditioning, private bathroom, free Wi-Fi.",
        "keywords": "Thoddoo rooms, Thoddoo Island Life rooms, deluxe double room Thoddoo, room with balcony Thoddoo, family room Thoddoo Maldives, air-conditioned room Maldives local island, cheap hotel rooms Maldives, Thoddoo accommodation",
        "image": "assets/il05.jpg",
        "hero": {"slides": [('assets/il05.jpg', 'center 55%', 'A welcome on your bed'), ('assets/il14.jpg', 'center 55%', 'Garden terrace rooms'), ('assets/il01.jpg', 'center 60%', 'Rooms around the tropical garden'), ('assets/il44.jpg', 'center 55%', 'Bikini beach, 15 minutes away')], "h1": "Your room <em>in the garden</em>", "lead": "Spacious, spotless rooms around a tropical garden, each with its own terrace or balcony."},
        "parts": ["rooms", "house-rules", "contact-cta"],
    },
    {
        "file": "dining.html",
        "title": "Dining & Beach Dinners | Thoddoo Island Life, Maldives",
        "description": "Breakfast with fresh island fruit, home-style Maldivian lunches, seafood barbecues and candle-lit dinners on the beach at Thoddoo Island Life guesthouse.",
        "keywords": "Thoddoo restaurant, breakfast Thoddoo, Maldivian food Thoddoo, seafood barbecue Thoddoo, romantic beach dinner Maldives, where to eat Thoddoo, halal food Maldives local island",
        "image": "assets/il75.jpg",
        "hero": {"slides": [('assets/il24.jpg', 'center 50%', 'Grilled reef fish from our kitchen'), ('assets/il25.jpg', 'center 45%', 'Dinner with friends at the guesthouse'), ('assets/il38.jpg', 'center 55%', 'Sunset on Thoddoo beach'), ('assets/il19.jpg', 'center 55%', 'Sunset on the west coast')], "h1": "Island <em>flavours</em>", "lead": "Fresh fruit from Thoddoo's farms, reef fish from the morning catch, and dinner on the sand."},
        "parts": ["dining", "contact-cta"],
    },
    {
        "file": "beach-dinner.html",
        "title": "Romantic Beach Dinner on Thoddoo | Honeymoon & Birthday",
        "description": "Private candle-lit beach dinners on Thoddoo, Maldives, for honeymoons, birthdays, anniversaries and proposals. Styled and arranged by Thoddoo Island Life.",
        "keywords": "romantic beach dinner Thoddoo, Maldives beach dinner, honeymoon dinner Maldives, birthday beach dinner Thoddoo, proposal dinner Maldives, anniversary dinner Thoddoo, candle-lit dinner on the beach Maldives, Maldives honeymoon ideas",
        "image": "assets/beach-dinner/sunset-canopy.jpg",
        "hero": {"slides": [('assets/beach-dinner/canopy-sea.jpg', 'center 52%', 'Private canopy dinner by the sea'), ('assets/beach-dinner/heart-aerial.jpg', 'center 46%', 'A heart of lights around your table, seen from above')], "h1": "Beach dinner <em>under the stars</em>", "lead": "A private table on the sand for honeymoons, birthdays, anniversaries and proposals."},
        "parts": ["beach-dinner", "contact-cta"],
        "faq_schema": True,
    },
    {
        "file": "thoddoo.html",
        "title": "Thoddoo Island & Things to Do | Thoddoo Island Life",
        "description": "Thoddoo, the green side of the Maldives: the Wow Road, Masjidhul Aisha, bikini beaches, turtles on the reef, fruit farms and sandbank trips from our tour desk.",
        "keywords": "Thoddoo island, things to do in Thoddoo, Vaau Magu, Wow Road Thoddoo, Masjidhul Aisha, Thoddoo bikini beach, Thoddoo snorkelling, Thoddoo turtles, Thoddoo sandbank, manta snorkelling Maldives, Thoddoo farms, watermelon island Maldives, North Ari Atoll excursions, best local island Maldives",
        "image": "assets/il44.jpg",
        "hero": {"slides": [('assets/thoddoo/wow-avenue.jpg', 'center 50%', 'Vaau Magu, the palm-lined Wow Road of Thoddoo')], "h1": "Thoddoo, <em>the green side</em>", "lead": "The Wow Road of palms, fruit farms, two bikini beaches and turtles on the reef."},
        "parts": ["island-intro", "experiences", "contact-cta"],
    },
    {
        "file": "plan.html",
        "title": "Plan Your Trip: How to Get to Thoddoo | Thoddoo Island Life",
        "description": "How to get from Malé airport to Thoddoo by seaplane, speedboat or ferry, plus private speed launches, private boat trips, local island rules and travel tips.",
        "keywords": "how to get to Thoddoo, Male to Thoddoo speedboat, private speedboat transfer Thoddoo, speed launch Maldives, private boat trip Thoddoo, Thoddoo seaplane, Thoddoo ferry, Thoddoo transfer, Velana airport to Thoddoo, Thoddoo FAQ, Maldives local island rules, Maldives travel tips 2027",
        "image": "assets/il27.jpg",
        "hero": {"slides": [('assets/il27.jpg', 'center 50%', 'Speedboat transfer to Thoddoo'), ('assets/il43.jpg', 'center 55%', 'Thoddoo beach')], "h1": "Your way <em>to Thoddoo</em>", "lead": "20 minutes by seaplane or about an hour by speedboat from Malé airport. Send us your flight time and we'll arrange it."},
        "parts": ["travel", "trip-extras", "faq"],
        "faq_schema": True,
    },
    {
        "file": "gallery.html",
        "title": "Photo Gallery | Thoddoo Island Life Guesthouse, Maldives",
        "description": "Photos of Thoddoo Island Life: rooms, garden, food, beach dinners and the beaches, reefs and farms of Thoddoo island.",
        "keywords": "Thoddoo Island Life photos, Thoddoo guesthouse pictures, Thoddoo beach photos, Thoddoo rooms photos, Maldives guesthouse photos",
        "image": "assets/il13.jpg",
        "hero": {"slides": [('assets/il96.jpg', '70% 40%', 'Our guesthouse, garden and balconies'), ('assets/il44.jpg', 'center 55%', 'Thoddoo beach'), ('assets/il38.jpg', 'center 55%', 'Sunset on Thoddoo beach')], "h1": "Life <em>on the island</em>", "lead": "Rooms, garden, food and island, as our guests see them."},
        "parts": ["gallery"],
    },
    {
        "file": "contact.html",
        "title": "Contact & Book Direct | Thoddoo Island Life, Maldives",
        "description": "Contact Thoddoo Island Life on WhatsApp to check availability and book direct. Address: Sabudheleemage, Dhilbahaaru Magu, Thoddoo 09010, Maldives.",
        "keywords": "book Thoddoo guesthouse, Thoddoo Island Life contact, Thoddoo Island Life WhatsApp, Thoddoo Island Life address, book direct Maldives guesthouse, best price Thoddoo",
        "image": "assets/new/entrance.jpg",
        "hero": {"slides": [('assets/new/entrance.jpg', '50% 35%', 'Sabudheleemage, Dhilbahaaru Magu'), ('assets/il13.jpg', 'center 55%', 'Our garden'), ('assets/il03.jpg', 'center 55%', 'Our tropical garden'), ('assets/il44.jpg', 'center 55%', "Thoddoo beach, 15 minutes' walk")], "h1": "Book direct, <em>save more</em>", "lead": "Send your dates and we'll reply personally on WhatsApp."},
        "parts": ["about"],
    },
]


EXTRA_PAGES = [
    {
        "file": "privacy.html",
        "title": "Privacy & Cookie Policy | Thoddoo Island Life",
        "description": "How Thoddoo Island Life uses cookies and the details you send us: what we store, why, and how to change your choice at any time.",
        "keywords": "Thoddoo Island Life privacy policy",
        "image": "assets/new/entrance.jpg",
        "label": "Privacy",
        "hero": {"slides": [('assets/il13.jpg', 'center 55%', 'Our garden'), ('assets/il10.jpg', 'center 50%', 'Your terrace in the garden')], "h1": "Privacy &amp; <em>cookies</em>", "lead": "Short and simple: what this website stores and why."},
        "parts": ["privacy"],
    },
    {
        "file": "404.html",
        "title": "Page not found | Thoddoo Island Life",
        "description": "This page could not be found.",
        "keywords": "",
        "image": "assets/new/entrance.jpg",
        "label": "Not found",
        "noindex": True,
        "hero": {"slides": [('assets/il19.jpg', 'center 55%', 'Sunset over Thoddoo'), ('assets/il44.jpg', 'center 55%', 'A sandbank near Thoddoo')], "h1": "Lost <em>at sea?</em>", "lead": "This page doesn't exist. Let's get you back to the island."},
        "parts": ["notfound"],
    },
]


LANGS = ["en", "ru"]
RU_DICT = json.loads((ROOT / "src" / "i18n" / "ru.json").read_text())
RU_META = json.loads((ROOT / "src" / "i18n" / "ru-meta.json").read_text())
MISSING = set()


def image_size(path):
    """(width, height) of a JPEG or PNG, read from its header; None if unknown."""
    try:
        data = Path(path).read_bytes()
    except OSError:
        return None
    if data[:8] == b"\x89PNG\r\n\x1a\n":
        return int.from_bytes(data[16:20], "big"), int.from_bytes(data[20:24], "big")
    if data[:2] != b"\xff\xd8":
        return None
    i = 2
    while i < len(data) - 9:
        if data[i] != 0xFF:
            i += 1
            continue
        marker = data[i + 1]
        if marker in (0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7, 0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF):
            return int.from_bytes(data[i + 7:i + 9], "big"), int.from_bytes(data[i + 5:i + 7], "big")
        if marker in (0xD8, 0x01) or 0xD0 <= marker <= 0xD7:
            i += 2
            continue
        i += 2 + int.from_bytes(data[i + 2:i + 4], "big")
    return None


def size_images(markup):
    """Give every local <img> its real width and height so the page doesn't jump while photos load."""
    def add(m):
        tag = m.group(0)
        if " width=" in tag:
            return tag
        src = re.search(r'src="(assets/[^"]+)"', tag)
        size = src and image_size(ROOT / src.group(1))
        if not size:
            return tag
        return tag[:4] + f' width="{size[0]}" height="{size[1]}"' + tag[4:]
    return re.sub(r"<img\b[^>]*>", add, markup)


def url(file, lang="en"):
    base = SITE_URL if lang == "en" else SITE_URL + "ru/"
    return base if file == "index.html" else base + file


def translate(markup, lang):
    """Swap English text nodes and text attributes for their translation."""
    if lang == "en":
        return markup
    table = RU_DICT

    def tr(text):
        key = " ".join(text.split())
        if not key or not re.search(r"[A-Za-z]", key):
            return None
        if key in table:
            return table[key]
        MISSING.add(key)
        return None

    def text_node(m):
        raw = m.group(1)
        new = tr(raw)
        if new is None:
            return m.group(0)
        lead = raw[: len(raw) - len(raw.lstrip())]
        trail = raw[len(raw.rstrip()):]
        return ">" + lead + new + trail + "<"

    def attr(m):
        new = tr(m.group(2))
        return m.group(0) if new is None else f'{m.group(1)}="{new}"'

    parts = re.split(r"(<script.*?</script>)", markup, flags=re.S)
    for i in range(0, len(parts), 2):
        parts[i] = re.sub(r">([^<]+)<", text_node, parts[i])
        parts[i] = re.sub(r'\b(alt|placeholder|aria-label|title|data-wa-text|data-cap)="([^"]+)"', attr, parts[i])
    return "".join(parts)


def typography(markup, lang):
    """Typographic quotes and apostrophes in visible text (never inside scripts)."""
    def pull(m):  # pull-quotes get their marks from CSS, so drop the typed ones
        inner = re.sub(r'^\s*["\u201c\u00ab]\s*|\s*["\u201d\u00bb]\s*$', "", m.group(2))
        return m.group(1) + inner + m.group(3)

    def node(m):
        t = m.group(1)
        if lang == "en":
            t = re.sub(r"(?<=\w)'(?=\w)", "\u2019", t)
            t = re.sub(r'"([^"]+)"', "\u201c\\1\u201d", t)
        return ">" + t + "<"

    parts = re.split(r"(<script.*?</script>)", markup, flags=re.S)
    for i in range(0, len(parts), 2):
        parts[i] = re.sub(r'(<blockquote class="pull">\s*<p>)(.*?)(</p>)', pull, parts[i], flags=re.S)
        parts[i] = re.sub(r">([^<]+)<", node, parts[i])
    return "".join(parts)


def localise_paths(markup, lang):
    if lang == "en":
        return markup
    for a in ('src="assets/', 'href="assets/', "url('assets/", 'href="css/', 'src="js/',
              'href="site.webmanifest"', 'poster="assets/'):
        markup = markup.replace(a, a.replace("assets/", "../assets/").replace("css/", "../css/")
                                .replace("js/", "../js/").replace("site.webmanifest", "../site.webmanifest"))
    # every entry of a srcset / imagesrcset list
    markup = re.sub(r'((?:srcset|imagesrcset)="[^"]*)',
                    lambda m: re.sub(r'(^|[",]\s*)(assets/)', r'\1../\2', m.group(1)), markup)
    return markup


def hotel_schema():
    amen = ["Free Wi-Fi", "Air conditioning", "Airport shuttle", "Breakfast", "Room service", "Free parking",
            "Garden", "24-hour front desk", "Tour desk", "Bicycle rental", "Snorkelling", "Non-smoking rooms"]
    return {
        "@context": "https://schema.org",
        "@type": "Hotel",
        "@id": SITE_URL + "#hotel",
        "name": NAME,
        "description": "Locally run guesthouse on Thoddoo island, Alif Alif Atoll, Maldives, a 15-minute walk from Thoddoo Beach.",
        "url": SITE_URL,
        "logo": SITE_URL + "assets/logo.png",
        "image": [SITE_URL + "assets/new/entrance.jpg", SITE_URL + "assets/il13.jpg", SITE_URL + "assets/il05.jpg"],
        "address": ADDRESS,
        "telephone": PHONE,
        "hasMap": MAP_URL,
        "containedInPlace": {"@type": "Place", "name": "Thoddoo island, Alif Alif (North Ari) Atoll, Maldives"},
        "potentialAction": {"@type": "ReserveAction", "target": SITE_URL + "contact.html#book"},
        "checkinTime": "12:00",
        "checkoutTime": "10:30",
        "petsAllowed": False,
        "paymentAccepted": "Cash, Credit Card", "currenciesAccepted": "USD",
        "availableLanguage": "English",
        "amenityFeature": [{"@type": "LocationFeatureSpecification", "name": a, "value": True} for a in amen],
        "sameAs": [BOOKING_URL, TRIPADVISOR_URL, INSTAGRAM_URL, FACEBOOK_URL, "https://www.agoda.com/thoddoo-island-life/hotel/male-city-and-airport-mv.html", "https://www.trip.com/hotels/thoddoo-hotel-detail-105446381/thoddoo-island-life/"],
    }


def rooms_schema():
    rooms = [
        ("Deluxe Double Room", "1 king bed or 2 twin beds, private terrace, garden view.", 2, "assets/il80.jpg"),
        ("Deluxe Double or Twin Room with Balcony", "1 queen bed or 2 twin beds, private balcony.", 2, "assets/il63.jpg"),
        ("Deluxe Double or Twin Room", "1 queen bed and 2 twin beds, garden view.", 4, "assets/il09.jpg"),
    ]
    return {
        "@context": "https://schema.org",
        "@graph": [{
            "@type": "HotelRoom",
            "name": n,
            "description": d,
            "image": SITE_URL + img,
            "occupancy": {"@type": "QuantitativeValue", "maxValue": occ},
            "containedInPlace": {"@id": SITE_URL + "#hotel"},
        } for n, d, occ, img in rooms],
    }


def website_schema():
    return {
        "@context": "https://schema.org",
        "@type": "WebSite",
        "@id": SITE_URL + "#website",
        "url": SITE_URL,
        "name": NAME,
        "alternateName": ["Thoddoo Island Life Guesthouse", "Island Life Thoddoo"],
        "inLanguage": ["en", "ru"],
        "publisher": {"@id": SITE_URL + "#hotel"},
    }


def webpage_schema(page, meta, lang):
    return {
        "@context": "https://schema.org",
        "@type": "WebPage",
        "@id": url(page["file"], lang) + "#webpage",
        "url": url(page["file"], lang),
        "name": meta["title"],
        "description": meta["description"],
        "inLanguage": lang,
        "isPartOf": {"@id": SITE_URL + "#website"},
        "about": {"@id": SITE_URL + "#hotel"},
        "primaryImageOfPage": SITE_URL + page["image"],
    }


def destination_schema():
    places = [
        ("Vaau Magu (the Wow Road)", "Palm-lined sandy road through Thoddoo's farms."),
        ("Masjidhul Aisha", "Mosque on Valhu Magu in the village centre."),
        ("Thoddoo bikini beach", "Designated tourist beach, a 15-minute walk from the guesthouse."),
        ("Thoddoo house reef", "Coral reef a few metres from the sand, with turtles."),
        ("Thoddoo fruit farms", "Papaya, watermelon, banana and passion-fruit farms in the centre of the island."),
    ]
    return {
        "@context": "https://schema.org",
        "@type": "TouristDestination",
        "name": "Thoddoo",
        "description": "Farming island in Alif Alif (North Ari) Atoll, Maldives, with bikini beaches, a house reef and fruit farms.",
        "url": url("thoddoo.html"),
        "touristType": ["Beach lovers", "Snorkellers", "Couples", "Families", "Budget travellers"],
        "includesAttraction": [{"@type": "TouristAttraction", "name": n, "description": d} for n, d in places],
    }


def faq_schema(faq_html):
    items = re.findall(r"<summary>(.*?)</summary><p>(.*?)</p>", faq_html, re.S)
    return {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [{
            "@type": "Question",
            "name": html.unescape(q),
            "acceptedAnswer": {"@type": "Answer", "text": html.unescape(re.sub("<.*?>", "", a))},
        } for q, a in items],
    }


def breadcrumb_schema(page, label, lang="en"):
    return {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Главная" if lang == "ru" else "Home", "item": url("index.html", lang)},
            {"@type": "ListItem", "position": 2, "name": label, "item": url(page["file"], lang)},
        ],
    }


def ld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False) + "</script>"


import hashlib as _hl
ASSET_V = _hl.md5((ROOT / "css" / "style.css").read_bytes() + (ROOT / "js" / "main.js").read_bytes()).hexdigest()[:8]


def head(page, lang="en"):
    e = html.escape
    img = SITE_URL + page["image"]
    meta = RU_META.get(page["file"], page) if lang == "ru" else page
    verify = "".join(f'\n<meta name="{n}" content="{e(v)}">' for n, v in (
        ("google-site-verification", GOOGLE_SITE_VERIFICATION), ("msvalidate.01", BING_SITE_VERIFICATION),
        ("yandex-verification", YANDEX_VERIFICATION)) if v)
    isize = image_size(ROOT / page["image"])
    img_dims = f'\n<meta property="og:image:width" content="{isize[0]}">\n<meta property="og:image:height" content="{isize[1]}">' if isize else ""
    pre = page["hero"]["slides"][0][0] if "hero" in page else ""
    preload = (f'\n<link rel="preload" as="image" href="{pre[:-4]}-sm.jpg" media="(max-width:700px)" fetchpriority="high">'
               f'\n<link rel="preload" as="image" href="{pre}" media="(min-width:701px)" fetchpriority="high">') if pre else ""
    if page["file"] == "index.html":
        preload = ('\n<link rel="preload" as="image" href="assets/new/frontage.jpg" '
                   'imagesrcset="assets/new/frontage-sm.jpg 900w, assets/new/frontage.jpg 1680w" '
                   'imagesizes="(max-width:980px) 100vw, 54vw" fetchpriority="high">')
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(meta['title'])}</title>
<meta name="description" content="{e(meta['description'])}">
<meta name="keywords" content="{e(meta['keywords'])}">
<meta name="robots" content="{'noindex,follow' if page.get('noindex') else 'index,follow,max-image-preview:large'}">
<meta name="author" content="{NAME}">
<link rel="canonical" href="{url(page['file'], lang)}">
<link rel="alternate" hreflang="en" href="{url(page['file'])}">
<link rel="alternate" hreflang="ru" href="{url(page['file'], 'ru')}">
<link rel="alternate" hreflang="x-default" href="{url(page['file'])}">{verify}{preload}
<meta name="theme-color" content="#0c2a34">
<meta name="geo.region" content="MV-02">
<meta name="geo.placename" content="Thoddoo, Alif Alif Atoll, Maldives">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{NAME}">
<meta property="og:locale" content="{'ru_RU' if lang == 'ru' else 'en_GB'}">
<meta property="og:locale:alternate" content="{'en_GB' if lang == 'ru' else 'ru_RU'}">
<meta property="og:title" content="{e(meta['title'])}">
<meta property="og:description" content="{e(meta['description'])}">
<meta property="og:url" content="{url(page['file'], lang)}">
<meta property="og:image" content="{img}">
<meta property="og:image:type" content="image/jpeg">{img_dims}
<meta property="og:image:alt" content="{NAME}, guesthouse on Thoddoo island, Maldives">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(meta['title'])}">
<meta name="twitter:description" content="{e(meta['description'])}">
<meta name="twitter:image" content="{img}">
<meta name="twitter:image:alt" content="{NAME}, guesthouse on Thoddoo island, Maldives">
<meta name="format-detection" content="telephone=no">
<link rel="icon" href="{'../' if lang == 'ru' else ''}favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="48x48" href="assets/favicon-48.png">
<link rel="icon" type="image/png" sizes="192x192" href="assets/icon-192.png">
<link rel="apple-touch-icon" href="assets/logo-180.png">
<link rel="manifest" href="site.webmanifest">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;1,400;1,500&family=Jost:wght@300;400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/style.css?v={ASSET_V}">
"""


def header(page, lang="en"):
    ru_nav = {"thoddoo.html": "Тодду", "beach-dinner.html": "Ужины на пляже", "plan.html": "Как добраться"}
    links = "\n".join(
        f'      <li><a href="{f}"{" class=\"active\" aria-current=\"page\"" if f == page["file"] else ""}>{ru_nav.get(f, label) if lang == "ru" else label}</a></li>'
        for f, label in NAV
    )
    return f"""<a class="skip" href="#main">Skip to content</a>
<header class="site-header" id="top">
  <div class="topbar">
    <span><i class="ic ic-clock"></i><span class="long">Maldives time</span><span class="short">Maldives</span> <b data-mvt>--:--</b> MVT</span>
    <span class="sep"></span>
    <span><i class="ic ic-wave"></i><span class="long">15-minute walk to the bikini beach</span><span class="short">15 min to the beach</span></span>
    <span class="sep hide-sm"></span>
    <span class="hide-sm"><i class="ic ic-boat"></i>Harbour pick-up arranged</span>
    <span class="sep hide-md"></span>
    <span class="hide-md"><i class="ic ic-tag"></i>Staff rated 9.5 on Booking.com</span>
  </div>
  <div class="nav-wrap">
  <nav class="nav" aria-label="Main">
    <a class="brand" href="index.html" aria-label="{NAME}, home">
      <img class="brand-mark" src="assets/logo-180.png" alt="" width="52" height="52">
      <span class="brand-text"><b>Thoddoo <i>Island Life</i></b><small>Maldives</small></span>
    </a>
    <ul class="nav-links" id="navLinks">
{links}
      <li class="nav-extra"><a class="btn btn-light" href="contact.html#book">Book Direct</a><a class="btn btn-ghost" href="#" data-wa><i class="ic ic-wa"></i>WhatsApp</a></li>
    </ul>
    <div class="lang-switch" aria-label="Language">
      <a href="{'../' if lang == 'ru' else ''}{page['file']}" hreflang="en" lang="en"{' aria-current="true"' if lang == 'en' else ''}>EN</a>
      <a href="{'' if lang == 'ru' else 'ru/'}{page['file']}" hreflang="ru" lang="ru"{' aria-current="true"' if lang == 'ru' else ''}>RU</a>
    </div>
    <a class="btn btn-dark nav-cta" href="contact.html#book">Book Direct</a>
    <button class="menu-btn" id="menuBtn" aria-label="Open menu" aria-expanded="false" aria-controls="navLinks">
      <span></span><span></span><span></span>
    </button>
  </nav>
  </div>
</header>
"""


def page_hero(page, label):
    """Split page header: title, breadcrumb and proof on one side, a sharp framed slideshow on the other."""
    h = page["hero"]
    slides = "".join(
        f'<div class="ph-slide{" on" if i == 0 else ""}" style="background-image:url(\'{img}\');--sm:url(\'/{img[:-4].lstrip("./")}-sm.jpg\');background-position:{pos}" data-cap="{cap}"></div>'
        for i, (img, pos, cap) in enumerate(h["slides"]))
    n = len(h["slides"])
    on = ' class="on"'
    dots = "".join(f'<button type="button"{on if i == 0 else ""} aria-label="Photo {i + 1}"></button>' for i in range(n))
    bar = (f'<div class="ph-bar"><span class="ph-cap">{h["slides"][0][2]}</span>'
           f'<span class="ph-count"><b>01</b> / {n:02d}</span><div class="ph-dots">{dots}</div></div>') if n > 1 else ""
    home_ic = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 10.5 12 3l9 7.5V20a1 1 0 0 1-1 1h-5v-6h-6v6H4a1 1 0 0 1-1-1z"/></svg>'
    return f"""<section class="page-hero ph2">
  <div class="container ph2-grid">
    <div class="ph-head">
      <nav aria-label="Breadcrumb"><ol class="crumbs"><li><a href="index.html">{home_ic}<span>Home</span></a></li><li aria-current="page">{label}</li></ol></nav>
      <h1>{h['h1']}</h1>
      <p class="ph2-lead">{h['lead']}</p>
      <ul class="ph2-proof">
        <li><b class="pf-bk">9.0</b><span>Booking.com<small>183 reviews</small></span></li>
        <li><b class="pf-g">4.9<i>★</i></b><span>Google<small>43 reviews</small></span></li>
      </ul>
    </div>
    <div class="ph-frame{' ph-tall' if page['file'] == 'gallery.html' else ''}">
      <div class="ph-slides" aria-hidden="true">{slides}</div>
      {bar}
    </div>
  </div>
</section>
"""


FOOTER = f"""<footer class="footer">
  <div class="container foot-cta">
    <div>
      <p class="eyebrow light">Thoddoo · North Ari Atoll</p>
      <h2>Your island stay <em>starts here</em></h2>
    </div>
    <div class="foot-cta-actions">
      <a class="btn btn-light" href="contact.html#book">Check availability<i class="ic ic-arrow"></i></a>
      <a class="btn btn-ghost" href="#" data-wa><i class="ic ic-wa"></i>WhatsApp us</a>
    </div>
  </div>
  <div class="container foot-grid">
    <div class="foot-brand">
      <a class="brand light" href="index.html"><img class="brand-mark" src="assets/logo-180.png" alt="" width="64" height="64"><span class="brand-text"><b>Thoddoo <i>Island Life</i></b><small>Maldives</small></span></a>
      <p>A small, locally run guesthouse on the garden island of Thoddoo. Fifteen minutes from the bikini beach.</p>
      <div class="foot-rating"><span class="score-badge">9.0</span><span><strong>Wonderful</strong><small>Booking.com guest rating</small></span></div>
    </div>
    <nav class="foot-col" aria-label="Stay">
      <h4>Stay</h4>
      <a href="rooms.html">Rooms</a><a href="dining.html">Dining</a><a href="beach-dinner.html">Beach dinner</a><a href="gallery.html">Gallery</a>
    </nav>
    <nav class="foot-col" aria-label="Discover">
      <h4>Discover</h4>
      <a href="thoddoo.html">Thoddoo island</a><a href="plan.html">Getting here</a><a href="plan.html#faq">FAQ</a><a href="rooms.html#house-rules">House rules</a>
    </nav>
    <div class="foot-col foot-contact">
      <h4>Get in touch</h4>
      <address class="foot-addr"><i class="ic ic-pin"></i><span>Sabudheleemage, Dhilbahaaru Magu<br>Thoddoo 09010, Alif Alif Atoll, Maldives</span></address>
      <div class="socials">
        <a class="soc soc-wa" href="#" data-wa aria-label="WhatsApp"><i class="ic ic-wa"></i></a>
        <a class="soc soc-viber" href="#" data-viber aria-label="Viber"><i class="ic ic-viber"></i></a>
        <a class="soc soc-ig" href="{INSTAGRAM_URL}" data-ig target="_blank" rel="noopener" aria-label="Instagram"><i class="ic ic-ig"></i></a>
        <a class="soc soc-fb" href="{FACEBOOK_URL}" data-fb target="_blank" rel="noopener" aria-label="Facebook"><i class="ic ic-fb"></i></a>
      </div>
    </div>
  </div>
  <div class="container foot-bottom">
    <p>© <span id="year"></span> {NAME}. All rights reserved.</p>
    <p class="foot-credit">Designed by <a href="mailto:rashidmohmednk@gmail.com" aria-label="Email Vista Design"><i class="ic ic-mail"></i>Vista Design</a></p>
    <a href="privacy.html">Privacy</a>
  </div>
</footer>

<a class="wa-float" href="#" data-wa aria-label="Chat with us on WhatsApp"><i class="ic ic-wa"></i></a>
<div class="mobile-bar">
  <a href="#" data-wa class="mb-wa"><i class="ic ic-wa"></i>WhatsApp</a>
  <a href="contact.html#book" class="mb-book">Book Direct</a>
</div>

<div class="lightbox" id="lightbox" hidden>
  <button class="lb-close" aria-label="Close">×</button>
  <button class="lb-prev" aria-label="Previous photo">‹</button>
  <figure><img alt=""><figcaption></figcaption></figure>
  <button class="lb-next" aria-label="Next photo">›</button>
</div>

<div class="popup" id="popup" hidden role="dialog" aria-modal="true" aria-labelledby="popupTitle">
  <div class="popup-card pp">
    <button class="lb-close dark pp-x" aria-label="Close">×</button>
    <figure class="pp-img"><img src="assets/il96.jpg" alt="Two-storey guesthouse building with balconies among frangipani trees" loading="lazy" width="1600" height="900" style="object-position:68% 45%"><figcaption>Thoddoo Island Life</figcaption></figure>
    <div class="pp-body">
      <p class="pp-eyebrow">Exclusive direct rate</p>
      <h3 id="popupTitle">Book direct, <em>pay less</em></h3>
      <p class="pp-lead">Message us before you book. You always get our best price, lower than on booking websites.</p>
      <ul class="pp-perks"><li>Best rate, guaranteed</li><li>No booking fees</li><li>Talk straight to your hosts</li></ul>
      <a class="btn pp-cta" href="#" data-wa data-wa-text="Hello Thoddoo Island Life! I would like to book direct and get your best rate."><svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path fill="currentColor" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8s-.4-.1-.6.1-.7.8-.8 1-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.3-.4.7-1.3a.5.5 0 0 0 0-.5l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.2.6a2.7 2.7 0 0 0 1.8-1.2 2.2 2.2 0 0 0 .2-1.2c-.1-.1-.3-.2-.5-.3z"/></svg>Get my direct rate</a>
      <button class="btn-link later pp-later">Maybe later</button>
    </div>
  </div>
</div>

<div class="cookies ck" id="cookies" hidden role="dialog" aria-labelledby="cookieTitle">
  <div class="ck-head"><span class="ck-ic" aria-hidden="true"><svg viewBox="0 0 24 24" width="20" height="20"><path fill="none" stroke="currentColor" stroke-width="1.4" d="M12 3a9 9 0 1 0 9 9 3 3 0 0 1-3.6-3.4A3 3 0 0 1 12 3z"/><circle cx="8.5" cy="11" r="1" fill="currentColor"/><circle cx="12" cy="15.5" r="1" fill="currentColor"/><circle cx="15.5" cy="12.5" r=".9" fill="currentColor"/></svg></span><h4 id="cookieTitle">Your privacy</h4></div>
  <p>We use a few cookies to remember your choices and to show the island map and fonts from Google. You decide.</p>
  <div class="cookie-actions">
    <button class="btn ck-yes" data-consent="all">Accept all</button>
    <button class="btn ck-no" data-consent="essential">Essential only</button>
  </div>
  <a class="ck-link" href="privacy.html">Read our privacy &amp; cookie policy</a>
</div>

<script src="js/main.js?v={ASSET_V}"></script>
</body>
</html>
"""


def build():
    labels = dict(NAV)
    (ROOT / "ru").mkdir(exist_ok=True)
    for lang in LANGS:
        for page in PAGES + EXTRA_PAGES:
            label = page.get("label") or labels[page["file"]]
            body = "\n\n".join((PARTS / f"{p}.html").read_text().strip() for p in page["parts"])
            chrome = header(page) + '\n<main id="main">\n' + (page_hero(page, label) + "\n" if "hero" in page else "")
            html_body = translate(header(page, lang), lang) + translate('\n<main id="main">\n' + (page_hero(page, label) + "\n" if "hero" in page else "") + body + "\n</main>\n\n" + FOOTER, lang)
            html_body = typography(html_body, lang)
            if lang == "ru":
                label = translate(f">{label}<", lang)[1:-1]
            meta = RU_META.get(page["file"], page) if lang == "ru" else page
            schemas = [hotel_schema()]
            if page["file"] == "index.html":
                schemas.append(website_schema())
            if not page.get("noindex"):
                schemas.append(webpage_schema(page, meta, lang))
            if page["file"] == "thoddoo.html":
                schemas.append(destination_schema())
            if page["file"] not in ("index.html", "404.html"):
                schemas.append(breadcrumb_schema(page, label, lang))
            if page["file"] == "rooms.html":
                schemas.append(rooms_schema())
            if page.get("faq_schema"):
                schemas.append(faq_schema(translate(body, lang)))
            out = head(page, lang) + "\n".join(ld(x) for x in schemas) + "\n</head>\n<body" + (f' data-ga="{GA4_ID}"' if GA4_ID else "") + ">\n" + html_body
            out = size_images(out)
            out = localise_paths(out, lang)
            if page.get("noindex"):  # 404 is served at any address, so its links must be absolute
                base = SITE_URL + ("ru/" if lang == "ru" else "")
                out = re.sub(r'((?:href|src|poster)="|url\(\')(?![a-z]+:|#|/|\{)', lambda m: m.group(1) + base, out)
                out = out.replace(SITE_URL + "ru/../", SITE_URL)
            # Link home pages by their main address ("./", "ru/") rather than "index.html",
            # so Google only ever sees the canonical URL.
            out = re.sub(r'href="([^"]*?)index\.html(#[^"]*)?"', lambda m: f'href="{m.group(1) or "./"}{m.group(2) or ""}"', out)
            dest = ROOT / page["file"] if lang == "en" else ROOT / "ru" / page["file"]
            dest.write_text(out)
        print("wrote", lang, "pages")
    if MISSING:
        (ROOT / "src" / "i18n" / "missing-ru.txt").write_text("\n".join(sorted(MISSING)) + "\n")
        print("untranslated:", len(MISSING), "-> src/i18n/missing-ru.txt")

    today = date.today().isoformat()
    sm = ['<?xml version="1.0" encoding="UTF-8"?>',
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for page in PAGES + [p for p in EXTRA_PAGES if not p.get("noindex")]:
        pri = "1.0" if page["file"] == "index.html" else "0.8"
        text = (ROOT / page["file"]).read_text()
        imgs = list(dict.fromkeys(re.findall(r'src="(assets/[^"]+\.jpg)"', text)))[:20]
        img_xml = "".join(f"<image:image><image:loc>{SITE_URL}{i}</image:loc></image:image>" for i in imgs)
        alts = "".join(f'<xhtml:link rel="alternate" hreflang="{l}" href="{url(page["file"], l)}"/>' for l in LANGS)
        for l in LANGS:
            sm.append(f"  <url><loc>{url(page['file'], l)}</loc>{alts}<lastmod>{today}</lastmod><priority>{pri}</priority>{img_xml}</url>")
    sm.append("</urlset>")
    (ROOT / "sitemap.xml").write_text("\n".join(sm) + "\n")
    (ROOT / "robots.txt").write_text(
        "# Every search engine and AI assistant is welcome to read this site.\n"
        "User-agent: *\nAllow: /\n\n"
        "# Named explicitly so AI search tools (ChatGPT, Perplexity, Claude, Gemini, Copilot) can quote us\n"
        + "".join(f"User-agent: {b}\n" for b in ("Googlebot", "Bingbot", "YandexBot", "Applebot", "GPTBot", "OAI-SearchBot",
                                                 "ChatGPT-User", "PerplexityBot", "ClaudeBot", "Claude-SearchBot", "Google-Extended"))
        + f"Allow: /\n\nSitemap: {SITE_URL}sitemap.xml\n")
    (ROOT / "llms.txt").write_text(llms_txt())
    if INDEXNOW_KEY:
        (ROOT / f"{INDEXNOW_KEY}.txt").write_text(INDEXNOW_KEY)
    (ROOT / "site.webmanifest").write_text(json.dumps({
        "name": NAME, "short_name": "Island Life", "start_url": "./", "scope": "./", "display": "standalone",
        "lang": "en", "description": "Locally run guesthouse on Thoddoo island, Maldives.",
        "background_color": "#f7f4ef", "theme_color": "#0c2a34",
        "icons": [{"src": "assets/logo-180.png", "sizes": "180x180", "type": "image/png"},
                  {"src": "assets/icon-192.png", "sizes": "192x192", "type": "image/png", "purpose": "any"},
                  {"src": "assets/icon-512.png", "sizes": "512x512", "type": "image/png", "purpose": "any"}],
    }, indent=2) + "\n")
    print("wrote sitemap.xml, robots.txt, site.webmanifest, llms.txt")


def llms_txt():
    """Plain-text summary for AI assistants (ChatGPT, Claude, Perplexity, Gemini). See llmstxt.org."""
    pages = "\n".join(f"- [{p['title']}]({url(p['file'])}): {p['description']}" for p in PAGES)
    ru = "\n".join(f"- [{RU_META[p['file']]['title']}]({url(p['file'], 'ru')})" for p in PAGES if p["file"] in RU_META)
    return f"""# {NAME}

> Small, locally run guesthouse on Thoddoo, a farming island in Alif Alif (North Ari) Atoll, Maldives. Garden and balcony rooms, fresh-fruit breakfasts, harbour pick-up, an island tour desk and private beach dinners, a 15-minute walk from Thoddoo's bikini beach.

## Key facts

- Address: Sabudheleemage, Dhilbahaaru Magu, Thoddoo 09010, Alif Alif Atoll, Maldives
- Phone, WhatsApp and Viber: {PHONE}
- Book direct: {SITE_URL}contact.html#book (WhatsApp reply with prices)
- Rooms: Deluxe Double Room (garden terrace, up to 2 guests); Deluxe Double or Twin Room with Balcony (up to 2); Deluxe Double or Twin Room for families (1 queen + 2 twin beds). All have air conditioning, a private bathroom, flat-screen TV, tea and coffee and free Wi-Fi.
- Check-in 12:00 to 18:30, check-out 10:00 to 10:30. Late arrivals and early departures are arranged.
- Getting there from Velana Airport (Malé): seaplane about 20 minutes (Thursdays and Saturdays), shared speedboat 60 to 90 minutes (daily), public ferry 4 to 5 hours (set days). The team meets guests at Thoddoo harbour.
- Food: continental breakfast with fresh island fruit, Maldivian lunches and dinners, seafood barbecues, private beach dinners.
- Activities: snorkelling with turtles, sandbank picnics, manta and dolphin trips, fishing, bike rides along Vaau Magu (the Wow Road), fruit-farm visits.
- Guest rating: 9.0 "Wonderful" on Booking.com; staff rated 9.5.
- House rules: no pets, non-smoking rooms, payment in cash or by card in USD (4% commission on card payments). Thoddoo is a local island, so no alcohol is served.
- Languages: English website with a full Russian version.

## Pages

{pages}

## На русском

{ru}

## Elsewhere

- Booking.com: {BOOKING_URL}
- Tripadvisor: {TRIPADVISOR_URL}
- Instagram: {INSTAGRAM_URL}
- Facebook: {FACEBOOK_URL}
"""


if __name__ == "__main__":
    build()
