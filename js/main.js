/* ==========================================================
   Thoddoo Island Life: site settings
   Put the guesthouse WhatsApp number here, digits only with
   country code, e.g. '9607771234'. Until it is set, booking
   buttons open the Booking.com page instead.
   ========================================================== */
const WHATSAPP_NUMBER = '9609748788';
const VIBER_NUMBER = '';      // leave empty to use the WhatsApp number
const INSTAGRAM_URL = 'https://www.instagram.com/thoddooislandlife/';
const FACEBOOK_URL = 'https://www.facebook.com/Experience.the.local.life/';
const EMAIL = '';             // e.g. 'hello@thoddooislandlife.com'
const BOOKING_URL = 'https://www.booking.com/hotel/mv/thoddoo-island-life.html';
const POPUP_DELAY_MS = 6000; // book-direct popup appears this long after the page opens

const $ = (s, el = document) => el.querySelector(s);
const $$ = (s, el = document) => [...el.querySelectorAll(s)];
const store = {
  get(k) { try { return localStorage.getItem(k); } catch (e) { return null; } },
  set(k, v) { try { localStorage.setItem(k, v); } catch (e) {} },
  del(k) { try { localStorage.removeItem(k); } catch (e) {} },
};

/* ---------- Analytics (GA4, only after consent) ---------- */
const GA_ID = document.body.dataset.ga;
function loadAnalytics() {
  if (!GA_ID || window.gtag) return;
  const s = document.createElement('script');
  s.async = true; s.src = `https://www.googletagmanager.com/gtag/js?id=${GA_ID}`;
  document.head.appendChild(s);
  window.dataLayer = window.dataLayer || [];
  window.gtag = function () { dataLayer.push(arguments); };
  gtag('js', new Date()); gtag('config', GA_ID, { anonymize_ip: true });
}
function track(name, params = {}) { if (window.gtag) gtag('event', name, params); }

/* ---------- WhatsApp links ---------- */
function waLink(text) {
  if (!WHATSAPP_NUMBER) return BOOKING_URL;
  return `https://wa.me/${WHATSAPP_NUMBER}?text=${encodeURIComponent(text || 'Hello Thoddoo Island Life! I would like to ask about a stay.')}`;
}
$$('[data-wa]').forEach(a => {
  a.href = waLink(a.dataset.waText);
  a.target = '_blank';
  a.rel = 'noopener';
  a.addEventListener('click', () => track('whatsapp_click', { location: a.className || 'link', page: location.pathname }));
});
if (WHATSAPP_NUMBER) {
  $$('.wa-text').forEach(a => (a.textContent = '+' + WHATSAPP_NUMBER.replace(/^(\d{3})(\d{3})(\d+)/, '$1 $2 $3')));
}

const viber = VIBER_NUMBER || WHATSAPP_NUMBER;
$$('[data-viber]').forEach(a => { if (viber) a.href = `viber://chat?number=%2B${viber}`; else a.hidden = true; });
$$('[data-mail]').forEach(a => { if (EMAIL) a.href = `mailto:${EMAIL}`; else a.hidden = true; });
$$('[data-ig]').forEach(a => { if (INSTAGRAM_URL) a.href = INSTAGRAM_URL; else a.hidden = true; });
$$('[data-fb]').forEach(a => { if (FACEBOOK_URL) a.href = FACEBOOK_URL; else a.hidden = true; });

/* ---------- Header & menu ---------- */
const header = $('.site-header');
const onScroll = () => header.classList.toggle('scrolled', window.scrollY > 40);
onScroll();
window.addEventListener('scroll', onScroll, { passive: true });

const menuBtn = $('#menuBtn');
menuBtn.addEventListener('click', () => {
  const open = document.body.classList.toggle('menu-open');
  menuBtn.setAttribute('aria-expanded', open);
});
$$('#navLinks a').forEach(a => a.addEventListener('click', () => {
  document.body.classList.remove('menu-open');
  menuBtn.setAttribute('aria-expanded', 'false');
}));

/* ---------- Maldives time (MVT, UTC+5) in the top bar ---------- */
const mvt = $$('[data-mvt]');
const tickMVT = () => {
  const t = new Date(Date.now() + 5 * 3600e3);
  const txt = String(t.getUTCHours()).padStart(2, '0') + ':' + String(t.getUTCMinutes()).padStart(2, '0');
  mvt.forEach(el => (el.textContent = txt));
};
if (mvt.length) { tickMVT(); setInterval(tickMVT, 15000); }

/* ---------- Photo slideshows (page headers and home hero) ---------- */
$$('.page-hero .ph-frame, [data-slideshow]').forEach(box => {
  const slides = $$('.ph-slide, .hg-slide', box), dots = $$('.ph-dots button', box);
  const cap = $('.ph-cap', box), num = $('.ph-count b', box);
  if (slides.length < 2) return;
  let cur = 0, timer;
  const show = i => {
    slides[cur].classList.remove('on'); dots[cur] && dots[cur].classList.remove('on');
    cur = (i + slides.length) % slides.length;
    slides[cur].classList.add('on'); dots[cur] && dots[cur].classList.add('on');
    if (cap) { cap.classList.add('swap'); setTimeout(() => { cap.textContent = slides[cur].dataset.cap || ''; cap.classList.remove('swap'); }, 250); }
    if (num) num.textContent = String(cur + 1).padStart(2, '0');
    const nx = slides[(cur + 1) % slides.length];
    if (nx.loading === 'lazy') nx.loading = 'eager';
  };
  const start = () => { clearInterval(timer); timer = setInterval(() => show(cur + 1), 5500); };
  dots.forEach((d, i) => d.addEventListener('click', () => { show(i); start(); }));
  let tx = 0;
  box.addEventListener('touchstart', e => (tx = e.touches[0].clientX), { passive: true });
  box.addEventListener('touchend', e => { const dx = e.changedTouches[0].clientX - tx; if (Math.abs(dx) > 45) { show(cur + (dx < 0 ? 1 : -1)); start(); } });
  start();
});

/* ---------- Reveal on scroll ---------- */
const revealer = new IntersectionObserver(entries => {
  entries.forEach(e => { if (e.isIntersecting) { e.target.classList.add('in'); revealer.unobserve(e.target); } });
}, { threshold: 0.12 });
$$('.reveal').forEach(el => revealer.observe(el));

/* Home hero: portrait film on phones, landscape crop of the same film on larger screens */
const heroVideo = $('#heroVideo');
if (heroVideo) {
  const pre = document.documentElement.lang === 'ru' ? '../' : '';
  const wide = window.matchMedia('(min-width: 641px)');
  const play = v => { v.muted = true; v.play().catch(() => {}); };
  let current = '', second = null;
  const setHero = () => {
    const kind = wide.matches ? 'wide' : 'tall';
    if (kind === current) return;
    current = kind;
    if (second) { second.remove(); second = null; }
    heroVideo.onended = null;
    if (kind === 'wide') {
      heroVideo.loop = true;
      heroVideo.poster = `${pre}assets/hero-field-wide-poster.jpg`;
      heroVideo.src = `${pre}assets/hero-field-wide.mp4`;
      play(heroVideo);
      return;
    }
    /* Phones: the manta clip first, then the Thoddoo aerial, then round again.
       The aerial sits on top and fades in and out, so there is no blank frame. */
    heroVideo.loop = false;
    heroVideo.poster = `${pre}assets/hero-manta-tall-poster.jpg`;
    heroVideo.src = `${pre}assets/hero-manta-tall.mp4`;
    second = heroVideo.cloneNode(false);
    second.removeAttribute('id');
    second.removeAttribute('autoplay');
    second.loop = false;
    second.classList.add('is-hidden');
    second.poster = `${pre}assets/hero-field-tall-poster.jpg`;
    second.src = `${pre}assets/hero-field-tall.mp4`;
    heroVideo.after(second);
    const top = second;
    heroVideo.onended = () => { top.currentTime = 0; play(top); top.classList.remove('is-hidden'); };
    top.onended = () => { heroVideo.currentTime = 0; play(heroVideo); top.classList.add('is-hidden'); };
    play(heroVideo);
  };
  setHero();
  wide.addEventListener ? wide.addEventListener('change', setHero) : wide.addListener(setHero);
}

$$('video[data-autoplay]').forEach(v => {
  new IntersectionObserver(([e]) => { e.isIntersecting ? v.play().catch(() => {}) : v.pause(); }, { threshold: 0.3 }).observe(v);
});

/* ---------- Lightbox ---------- */
const RU = document.documentElement.lang === 'ru';
const BASE = RU ? '../' : '';
const P = n => `${BASE}assets/${n}.jpg`;
const lb = $('#lightbox');
const lbImg = $('img', lb);
const lbCap = $('figcaption', lb);
let lbList = [], lbIdx = 0;
function showLB() {
  const item = lbList[lbIdx];
  lbImg.src = P(item.src); lbImg.alt = item.cap;
  lbCap.textContent = `${lbIdx + 1} / ${lbList.length}`;
}
function openLB(list, idx) { lbList = list; lbIdx = idx; showLB(); lb.hidden = false; document.body.style.overflow = 'hidden'; }
function closeLB() { lb.hidden = true; document.body.style.overflow = ''; }
const step = d => { lbIdx = (lbIdx + d + lbList.length) % lbList.length; showLB(); };
$('.lb-close', lb).onclick = closeLB;
$('.lb-prev', lb).onclick = () => step(-1);
$('.lb-next', lb).onclick = () => step(1);
lb.addEventListener('click', e => { if (e.target === lb) closeLB(); });
document.addEventListener('keydown', e => {
  if (lb.hidden) return;
  if (e.key === 'Escape') closeLB();
  if (e.key === 'ArrowLeft') step(-1);
  if (e.key === 'ArrowRight') step(1);
});
let tx = 0;
lb.addEventListener('touchstart', e => (tx = e.touches[0].clientX), { passive: true });
lb.addEventListener('touchend', e => { const dx = e.changedTouches[0].clientX - tx; if (Math.abs(dx) > 50) step(dx < 0 ? 1 : -1); });

/* ---------- Room galleries ---------- */
const ROOM_SETS = {
  room1: ['il72', 'il13', 'il93', 'il58', 'il64', 'il57', 'il80', 'il79'],
  room2: ['il63', 'il96', 'il92', 'il04', 'il05', 'il06', 'il60', 'il94'],
  room3: ['il09', 'il08', 'il95', 'il07', 'il76', 'il68', 'il69', 'il59'],
};
const ROOM_NAMES = RU
  ? { room1: 'Двухместный номер делюкс', room2: 'Номер делюкс с балконом (двуспальная или две кровати)', room3: 'Номер делюкс (двуспальная или две кровати)' }
  : { room1: 'Deluxe Double Room', room2: 'Deluxe Double or Twin Room with Balcony', room3: 'Deluxe Double or Twin Room' };
Object.entries(ROOM_SETS).forEach(([key, list]) => {
  const items = list.map(src => ({ src, cap: ROOM_NAMES[key] }));
  $$(`[data-gallery="${key}"] button`).forEach(b => b.addEventListener('click', () => openLB(items, +b.dataset.index)));
  $$(`[data-open-gallery="${key}"]`).forEach(b => b.addEventListener('click', () => openLB(items, 0)));
});

/* ---------- Gallery page ---------- */
const GALLERY = {
  guesthouse: ['new/entrance', 'il13', 'il01', 'il10', 'il62', 'il48', 'il61', 'il03', 'il02'],
  rooms: ['il05', 'il80', 'il63', 'il04', 'il09', 'il64', 'il06', 'il58', 'il60', 'il93', 'il07', 'il77', 'il94', 'il57', 'il08', 'il79', 'il92', 'il76', 'il66', 'il68', 'il72', 'il78', 'il95', 'il59'],
  food: ['beach-dinner/sunset-canopy', 'beach-dinner/night-canopy', 'il75', 'il70', 'il49', 'il24', 'il33', 'il23', 'il73', 'il36', 'il71', 'il85', 'il89', 'il86', 'il90', 'il29', 'il35', 'il21', 'il22', 'il30', 'il91'],
  island: ['il19', 'il38', 'il20', 'il87', 'il43', 'il46', 'il31', 'il45', 'il84', 'il39', 'il17'],
};
const LABEL = RU
  ? { rooms: 'Номера', guesthouse: 'Гестхаус', food: 'Еда и ужины на пляже', island: 'Остров Тодду' }
  : { rooms: 'Rooms', guesthouse: 'Guesthouse', food: 'Food & beach dinners', island: 'Thoddoo island' };
const GR = {"beach-dinner/night-canopy":0.818,"beach-dinner/sunset-canopy":0.75,"il01":1.778,"il02":1.778,"il03":1.778,"il04":1.778,"il05":1.778,"il06":1.778,"il07":1.778,"il08":1.778,"il09":1.778,"il10":1.778,"il13":1.905,"il17":1.333,"il19":1.333,"il20":1.333,"il21":1.333,"il22":1.333,"il23":1.333,"il24":1.333,"il29":1.333,"il30":1.33,"il31":1.336,"il33":1.333,"il35":1.333,"il36":1.333,"il38":1.333,"il39":1.333,"il43":1.333,"il45":1.333,"il46":1.333,"il48":2.112,"il49":1.242,"il50":1.501,"il51":1.333,"il52":1.333,"il53":1.333,"il54":1.333,"il56":1.333,"il57":1.333,"il58":1.333,"il59":1.333,"il60":1.778,"il61":1.778,"il62":1.736,"il63":1.778,"il64":1.333,"il66":1.333,"il68":1.778,"il70":0.819,"il71":1.333,"il72":1.778,"il73":1.333,"il75":1.333,"il76":1.778,"il77":1.778,"il78":1.778,"il79":1.778,"il80":1.778,"il84":0.75,"il85":0.75,"il86":0.75,"il87":0.75,"il88":0.75,"il89":0.75,"il90":1.333,"il91":0.562,"il92":1.778,"il93":1.389,"il94":1.778,"il95":1.778,"island/hero-sandbank":1.452,"island/seaplane":1.498,"island/th-turtle":0.876,"island/vaau-magu":1.779,"island/watermelon":1.5,"thoddoo-aerial":0.75,"thoddoo-beach-aerial":1.333,"thoddoo-boat-sunset":1.5,"thoddoo-lagoon":1.333,"thoddoo-palm-path":0.75,"thoddoo-palm-sunset":1.333,"thoddoo-sunset-beach":1.333,"unsplash/beach-aerial":1.5,"unsplash/clear-beach":1.333,"unsplash/farm-road-aerial":0.75,"unsplash/island-aerial":0.75,"unsplash/palm-road":0.75,"unsplash/speedboat-wake":1.333,"unsplash/swing-sunset":0.679};  // width / height of each gallery photo
const masonry = $('#masonry');
if (masonry) {
  const moreBtn = $('#moreBtn');
  let filter = 'all', shown = 24;
  const currentList = () => {
    const cap = k => LABEL[k];
    if (filter !== 'all') return GALLERY[filter].map(src => ({ src, cap: cap(filter) }));
    const out = [], keys = Object.keys(GALLERY), max = Math.max(...keys.map(k => GALLERY[k].length));
    for (let i = 0; i < max; i++) keys.forEach(k => GALLERY[k][i] && out.push({ src: GALLERY[k][i], cap: cap(k) }));
    return out;
  };
  const render = () => {
    const list = currentList();
    masonry.innerHTML = '';
    list.slice(0, shown).forEach((item, i) => {
      const b = document.createElement('button');
      b.innerHTML = `<img src="${/^(island|unsplash|new)\//.test(item.src) ? P(item.src + '-sm') : P(item.src)}" alt="${item.cap}, Thoddoo Island Life" loading="lazy">`;
      b.dataset.k = item.src;
      b.onclick = () => openLB(list, i);
      masonry.appendChild(b);
    });
    moreBtn.hidden = shown >= list.length;
    justify();
    $$('img', masonry).forEach(im => { if (!im.complete) im.addEventListener('load', justify, { once: true }); });
  };
  /* Lay the photos out in straight rows: every photo in a row has the same height and shows in full */
  let raf = 0;
  function justify() {
    cancelAnimationFrame(raf);
    raf = requestAnimationFrame(() => {
      const items = [...masonry.children], W = masonry.clientWidth;
      if (!W || !items.length) return;
      const gap = W > 640 ? 14 : 8, target = W > 900 ? 240 : W > 560 ? 190 : 130;
      const ratio = b => { const im = b.firstElementChild; return (im && im.naturalWidth ? im.naturalWidth / im.naturalHeight : GR[b.dataset.k]) || 1.5; };
      const place = (row, sum, last) => {
        const inner = W - gap * (row.length - 1);
        let h = inner / sum;
        const fill = !last || h <= target * 1.2;
        if (!fill) h = target;
        let used = 0;
        row.forEach((b, i) => {
          const w = fill && i === row.length - 1 ? inner - used : Math.round(ratio(b) * h);
          used += w; b.style.width = w + 'px'; b.style.height = Math.round(h) + 'px';
        });
      };
      let row = [], sum = 0;
      items.forEach(b => {
        row.push(b); sum += ratio(b);
        if (sum * target + gap * (row.length - 1) >= W) { place(row, sum, false); row = []; sum = 0; }
      });
      if (row.length) place(row, sum, true);
    });
  }
  window.addEventListener('resize', justify, { passive: true });
  $$('.filters button').forEach(btn => btn.addEventListener('click', () => {
    $$('.filters button').forEach(b => b.classList.remove('on'));
    btn.classList.add('on'); filter = btn.dataset.filter; shown = 24; render();
  }));
  moreBtn.addEventListener('click', () => { shown += 12; render(); });
  render();
}

/* ---------- Reviews slider ---------- */
const rv = $('#rvTrack');
if (rv) {
  const cards = $$('.rv', rv);
  const count = $('#rvCount');
  const cardStep = () => cards[0].getBoundingClientRect().width + 20;
  rv.addEventListener('scroll', () => {
    const i = Math.round(rv.scrollLeft / cardStep());
    count.textContent = `${Math.min(i + 1, cards.length)} / ${cards.length}`;
  }, { passive: true });
  $('#rvPrev').onclick = () => rv.scrollBy({ left: -cardStep(), behavior: 'smooth' });
  $('#rvNext').onclick = () => {
    const atEnd = rv.scrollLeft + rv.clientWidth >= rv.scrollWidth - 5;
    rv.scrollTo({ left: atEnd ? 0 : rv.scrollLeft + cardStep(), behavior: 'smooth' });
  };
}

/* ---------- Booking forms ---------- */
// Dates as the guest's own calendar day (toISOString would shift them by the time zone)
const iso = d => `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`;
const day = v => new Date(v + 'T00:00');
$$('input[type="date"]').forEach(i => (i.min = iso(new Date())));
$$('form').forEach(f => {
  const inp = f.elements.in, out = f.elements.out;
  if (!inp || !out) return;
  inp.addEventListener('change', () => {
    out.min = inp.value;
    if (!out.value || out.value <= inp.value) { const d = day(inp.value); d.setDate(d.getDate() + 3); out.value = iso(d); }
  });
});

// Home page quick form -> contact page with the values in the link
const quick = $('#quickBook');
if (quick) {
  const fmt = v => new Date(v + 'T00:00').toLocaleDateString(RU ? 'ru-RU' : 'en-GB', { weekday: 'short', day: 'numeric', month: 'short' });
  $$('.qb-date', quick).forEach(l => {
    const inp = $('input', l), b = $('b', l), ph = b.textContent;
    const sync = () => { b.textContent = inp.value ? fmt(inp.value) : ph; l.classList.toggle('set', !!inp.value); };
    inp.addEventListener('change', () => setTimeout(() => $$('.qb-date', quick).forEach(x => x._sync && x._sync()), 0));
    l._sync = sync;
    l.addEventListener('click', e => { if (e.target !== inp) { e.preventDefault(); } try { inp.showPicker(); } catch (_) { inp.focus(); } });
    sync();
  });
  $$('.stepper', quick).forEach(s => {
    const inp = $('input', s);
    $$('button', s).forEach(btn => btn.addEventListener('click', () => {
      const v = Math.min(+inp.max, Math.max(+inp.min, (+inp.value || 0) + +btn.dataset.step));
      inp.value = v;
    }));
  });
}
if (quick) quick.addEventListener('submit', e => {
  e.preventDefault();
  const q = quick.elements;
  const adults = Math.max(1, parseInt(q.adults.value, 10) || 1);
  const kids = Math.max(0, parseInt(q.kids.value, 10) || 0);
  const qs = new URLSearchParams({ in: q.in.value, out: q.out.value, adults, kids });
  track('check_availability', { from: 'home_hero' });
  location.href = `contact.html?${qs}#book`;
});

const bookForm = $('#book');
if (bookForm) {
  const f = bookForm.elements;
  const params = new URLSearchParams(location.search);
  if (params.get('in')) f.in.value = params.get('in');
  if (params.get('out')) f.out.value = params.get('out');
  if (params.get('adults')) f.adults.value = params.get('adults');
  if (params.get('kids')) f.kids.value = params.get('kids');
  if (params.get('room')) f.room.value = params.get('room');
  if (params.get('note') === 'beach-dinner') {
    const occ = params.get('occasion');
    const OCC_RU = { Honeymoon: 'медового месяца', Birthday: 'дня рождения', Anniversary: 'годовщины', Proposal: 'предложения руки и сердца', 'Family celebration': 'семейного праздника', 'Romantic evening': 'романтического вечера' };
    f.note.value = RU
      ? (occ ? `Хочу заказать ужин на пляже для ${OCC_RU[occ] || occ}.` : 'Хочу заказать ужин на пляже.')
      : (occ ? `I'd like to arrange a beach dinner for a ${occ.toLowerCase()}.` : "I'd like to arrange a beach dinner.");
  }


  /* Country list: every country, named in the page language; the WhatsApp message keeps the English name */
  const cSel = bookForm.querySelector('[data-countries]');
  if (cSel) {
    const codes = 'AF AX AL DZ AS AD AO AI AG AR AM AW AU AT AZ BS BH BD BB BY BE BZ BJ BM BT BO BA BW BR BN BG BF BI CV KH CM CA KY CF TD CL CN CO KM CG CD CK CR CI HR CU CW CY CZ DK DJ DM DO EC EG SV GQ ER EE SZ ET FJ FI FR GF PF GA GM GE DE GH GI GR GL GD GP GU GT GG GN GW GY HT HN HK HU IS IN ID IR IQ IE IM IL IT JM JP JE JO KZ KE KI XK KW KG LA LV LB LS LR LY LI LT LU MO MG MW MY MV ML MT MH MQ MR MU YT MX FM MD MC MN ME MS MA MZ MM NA NR NP NL NC NZ NI NE NG KP MK NO OM PK PW PS PA PG PY PE PH PL PT PR QA RE RO RU RW WS SM ST SA SN RS SC SL SG SX SK SI SB SO ZA KR SS ES LK SD SR SE CH SY TW TJ TZ TH TL TG TO TT TN TR TM TC TV UG UA AE GB US UY UZ VU VA VE VN VG VI YE ZM ZW'.split(' ');
    const en = new Intl.DisplayNames(['en'], { type: 'region' }), loc = new Intl.DisplayNames([RU ? 'ru' : 'en'], { type: 'region' });
    const list = codes.map(c => ({ c, en: en.of(c), name: loc.of(c) })).sort((a, b) => a.name.localeCompare(b.name, RU ? 'ru' : 'en'));
    list.forEach(o => { const op = document.createElement('option'); op.value = o.en; op.textContent = o.name; cSel.appendChild(op); });
  }
  const fmt = v => v ? day(v).toLocaleDateString('en-GB', { day: 'numeric', month: 'short', year: 'numeric' }) : '-';
  bookForm.addEventListener('submit', e => {
    e.preventDefault();
    const nights = f.in.value && f.out.value ? Math.round((day(f.out.value) - day(f.in.value)) / 864e5) : '';
    const msg = [
      'Hello Thoddoo Island Life! I would like to book direct.',
      '',
      `Name: ${f.title.value} ${f.name.value}`,
      `Country: ${f.country.value}`,
      `Check-in: ${fmt(f.in.value)}`,
      `Check-out: ${fmt(f.out.value)}${nights ? ` (${nights} nights)` : ''}`,
      `Room: ${f.room.value}`,
      `Guests: ${f.adults.value} adult(s), ${f.kids.value} child(ren)`,
      f.note.value ? `Note: ${f.note.value}` : '',
      RU ? 'Guest language: Russian' : '',
    ].filter(Boolean).join('\n');
    track('generate_lead', { method: 'whatsapp_form', room: f.room.value, nights });
    window.open(waLink(msg), '_blank', 'noopener');
  });
}

/* ---------- Map (needs consent) ---------- */
function loadMap() {
  $$('iframe[data-src]').forEach(fr => { fr.src = fr.dataset.src; fr.removeAttribute('data-src'); });
  $$('[data-load-map]').forEach(b => b.remove());
}
$$('[data-load-map]').forEach(b => b.addEventListener('click', loadMap));

/* ---------- Cookie notice, then book-direct popup ---------- */
const cookies = $('#cookies');
const popup = $('#popup');
function applyConsent(choice) {
  if (choice === 'all') { loadMap(); loadAnalytics(); }
}
function schedulePopup() {
  if (store.get('til-popup')) return;
  setTimeout(() => {
    if (lb.hidden && !document.body.classList.contains('menu-open') && cookies.hidden) {
      popup.hidden = false;
      track('view_promotion', { promotion_name: 'book_direct_popup' });
    }
  }, POPUP_DELAY_MS);
}
const consent = store.get('til-consent');
if (consent) { applyConsent(consent); schedulePopup(); }
else cookies.hidden = false;
$$('[data-consent]', cookies).forEach(b => b.addEventListener('click', () => {
  const choice = b.dataset.consent;
  store.set('til-consent', choice);
  cookies.hidden = true;
  applyConsent(choice);
  schedulePopup();
}));
$$('[data-reset-consent]').forEach(b => b.addEventListener('click', () => {
  store.del('til-consent'); cookies.hidden = false;
}));

const closePopup = () => { popup.hidden = true; store.set('til-popup', '1'); };
$('.lb-close', popup).onclick = closePopup;
$('.later', popup).onclick = closePopup;
$('[data-wa]', popup).addEventListener('click', closePopup);
popup.addEventListener('click', e => { if (e.target === popup) closePopup(); });
document.addEventListener('keydown', e => { if (e.key === 'Escape' && !popup.hidden) closePopup(); });

$('#year').textContent = new Date().getFullYear();
