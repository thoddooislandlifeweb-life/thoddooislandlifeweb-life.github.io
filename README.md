# Thoddoo Island Life

Website for Thoddoo Island Life guesthouse, Thoddoo, Maldives. Plain HTML, CSS and JavaScript; works on desktop and phones.

## Pages

| Page | File |
| --- | --- |
| Home | `index.html` |
| Rooms (3 room types, house rules) | `rooms.html` |
| Dining and beach dinners | `dining.html` |
| Thoddoo island and things to do | `thoddoo.html` |
| Plan your trip (transfers, FAQ) | `plan.html` |
| Gallery | `gallery.html` |
| Contact and booking form | `contact.html` |
| Privacy and cookies | `privacy.html` |
| Not found | `404.html` |

## How to edit

The pages are generated. Don't edit the root `.html` files directly:

1. Change the content in `src/parts/*.html` (one file per section), or page titles and descriptions in `src/build.py`.
2. Run `python3 src/build.py`. It rewrites all pages plus `sitemap.xml`, `robots.txt` and `site.webmanifest`.

Design is in `css/style.css`; behaviour (galleries, booking form, cookie notice, popup) is in `js/main.js`.

## Settings to fill in before going live

| Setting | Where | What |
| --- | --- | --- |
| `WHATSAPP_NUMBER` | `js/main.js` | Digits with country code, e.g. `9607771234`. Until set, booking buttons open Booking.com. |
| `SITE_URL` | `src/build.py` | The live address, with trailing slash (now `https://www.thoddooislandlife.com/`). Used for SEO links and the sitemap. Rebuild after changing. |
| `GOOGLE_SITE_VERIFICATION`, `BING_SITE_VERIFICATION`, `YANDEX_VERIFICATION` | `src/build.py` | Search engine verification codes (see the SEO section). Rebuild after changing. |
| `GA4_ID` | `src/build.py` | Optional Google Analytics 4 ID (`G-...`). Loads only after cookie consent. Rebuild after changing. |
| `POPUP_DELAY_MS` | `js/main.js` | How long before the "book direct" popup appears (default 6 seconds). |

## SEO: getting found on Google, Bing, Yandex, maps and AI assistants

No website can be guaranteed the number one spot. What decides "guesthouse in Thoddoo" searches is mostly the map listing, reviews and links from other sites, so the steps outside the website below matter as much as the code.

### Already built into the website

- A unique title (under 60 characters) and description (under 160) on every page, in English and Russian
- Canonical links, `hreflang` English/Russian links and an image sitemap with both languages
- Structured data: Hotel (address, phone, map, check-in times, amenities, Booking.com/Tripadvisor/Instagram/Facebook profiles), HotelRoom, WebSite (site name in results), WebPage, BreadcrumbList, FAQPage and TouristDestination (Thoddoo and its sights)
- Open Graph and Twitter previews with image sizes, so links look right on WhatsApp, Facebook, Instagram, Telegram and X
- Favicons in every size Google, Bing and phones ask for, and an installable web app manifest
- `robots.txt` that welcomes search engines and AI search tools (ChatGPT, Perplexity, Claude, Gemini, Copilot)
- `llms.txt`: a plain summary of the guesthouse (facts, rooms, getting there, contacts) that AI assistants read
- Width and height on every photo so pages don't jump while loading (better Core Web Vitals); lazy-loaded photos and a preloaded first image
- The 404 page works at any address
- IndexNow: Bing and Yandex can re-read changed pages within minutes

### Settings to fill in (`src/build.py`, then rebuild)

| Setting | Where to get it |
| --- | --- |
| `GOOGLE_SITE_VERIFICATION` | Google Search Console → add property → "HTML tag" method → copy only the `content` value |
| `BING_SITE_VERIFICATION` | Bing Webmaster Tools → add site → "HTML meta tag" → copy the `msvalidate.01` value (or simply import the site from Google Search Console, no code needed) |
| `YANDEX_VERIFICATION` | Yandex Webmaster → add site → "Meta tag" → copy the `yandex-verification` value |

### After publishing

1. **Google Search Console**: verify, submit `sitemap.xml`, then "URL inspection" → "Request indexing" for the home, rooms and beach dinner pages (and their `/ru/` versions).
2. **Bing Webmaster Tools**: import from Google Search Console. Bing also feeds Yahoo, DuckDuckGo, ChatGPT search and Microsoft Copilot.
3. **Yandex Webmaster**: verify and submit `sitemap.xml`. Most Russian-speaking travellers search on Yandex.
4. **IndexNow**: runs by itself after each update (GitHub Actions, "Notify search engines"). To send it by hand: `python3 src/indexnow.py`.

### Outside the website (the biggest wins)

- **Google Business Profile**: claim or create the guesthouse listing, add the website, phone, WhatsApp, photos and opening hours. This drives the map results for "guesthouse Thoddoo".
- **Google Hotel Center "free booking links"**: shows the official website next to Booking.com in Google hotel prices.
- **Google reviews**: ask every happy guest; share the review link on WhatsApp at check-out. Reply to every review.
- **Apple Business Connect** (Apple Maps, Siri), **Bing Places** and **Yandex Business** (Yandex Maps): the same listing, same name, address and phone everywhere.
- **Tripadvisor and Booking.com**: add the website link where allowed and keep the photos and description current.
- **Instagram and Facebook**: put the website link in the bio and in posts; post beach dinners, turtles and room photos regularly.
- **Links from other sites**: ask Thoddoo travel blogs, Maldives local-island guides, transfer and dive operators you work with to link to the website.
- **Own domain** (optional): a name such as `thoddooislandlife.com` looks more trustworthy and is easier to share. Change `SITE_URL` in `src/build.py`, rebuild, and set the domain in GitHub Pages settings.

## Booking tracking

With `GA4_ID` set, these events are sent: `whatsapp_click`, `generate_lead` (booking form sent), `check_availability` (home page form) and `view_promotion` (popup shown). Mark `generate_lead` as a key event in GA4.

## Preview locally

Run `python3 -m http.server` in this folder and open http://localhost:8000.

## Russian version (`/ru/`)

Every page is also built in Russian under `ru/`, with an EN | RU switch in the header, `hreflang` links on both versions and both languages in `sitemap.xml`.

- Translations: `src/i18n/ru.json` (English text → Russian). Page titles and descriptions: `src/i18n/ru-meta.json`.
- After editing any English text in `src/parts/`, run `python3 src/build.py`. Any new text without a Russian translation is listed in `src/i18n/missing-ru.txt`. Add it to `ru.json` and build again. Names such as "Thoddoo Island Life", "WhatsApp" and the photo credits are left in English on purpose.
- WhatsApp booking messages from the Russian pages stay in English (so the staff can read them) and end with "Guest language: Russian".
