#!/usr/bin/env python3
"""
Generator pentru paginile de arii de practică.

    python3 tools/build_servicii.py

Conținutul editabil se află în `tools/servicii.json`. Sprite-ul de icoane este
preluat automat din index.html, ca să existe o singură sursă pentru grafică.
"""
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "servicii"
OUT.mkdir(exist_ok=True)

PHONE = "0748 091 492"
TEL = "+40748091492"
EMAIL = "bogdan.onea@advocatum.eu"
MAPS = ("https://www.google.com/maps/search/?api=1&amp;"
        "query=Strada+George+Co%C8%99buc+25A,+Baia+Mare+430222")

AREAS = json.loads((ROOT / "tools" / "servicii.json").read_text(encoding="utf-8"))
BY_SLUG = {a["slug"]: a for a in AREAS}

# --- sprite-ul de icoane, extras din index.html -----------------------------
_index = (ROOT / "index.html").read_text(encoding="utf-8")
_start = _index.index('<svg xmlns="http://www.w3.org/2000/svg" style="position:absolute')
_end = _index.index("</svg>", _index.rindex('<symbol id="i-map"')) + len("</svg>")
SPRITE = _index[_start:_end]

FAVICON = ("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E"
           "%3Crect width='64' height='64' fill='%23070b11'/%3E"
           "%3Crect x='6' y='6' width='52' height='52' fill='none' stroke='%23b08d57' stroke-width='2'/%3E"
           "%3Ctext x='32' y='43' font-family='Georgia,serif' font-size='28' fill='%23dcc49a' "
           "text-anchor='middle'%3EOB%3C/text%3E%3C/svg%3E")

NAV_ITEMS = [
    ("../index.html#cabinet", "Cabinet"),
    ("../index.html#practica", "Arii de practică"),
    ("../index.html#proces", "Cum lucrăm"),
    ("../index.html#onorarii", "Onorarii"),
    ("../index.html#intrebari", "Întrebări"),
    ("../index.html#contact", "Contact"),
]

BRAND = """<a class="brand" href="{href}">
      <span class="brand__mark"><span>OB</span></span>
      <span class="brand__text">
        <span class="brand__name">Onea Bogdan Ionuț</span>
        <span class="brand__sub">Cabinet de avocat</span>
      </span>
    </a>"""


def header() -> str:
    nav = "\n".join(f'      <a href="{h}">{t}</a>' for h, t in NAV_ITEMS)
    drawer_nav = "\n".join(
        f'    <a href="{h}">{"Întrebări frecvente" if t == "Întrebări" else t}</a>'
        for h, t in NAV_ITEMS
    )
    return f"""
<header class="site-header is-stuck">
  <div class="wrap header-inner">
    {BRAND.format(href="../index.html")}
    <nav class="nav" aria-label="Navigație principală">
{nav}
    </nav>
    <div class="header-actions">
      <a class="header-phone" href="tel:{TEL}">
        <svg aria-hidden="true"><use href="#i-phone"></use></svg>
        {PHONE}
      </a>
      <a class="btn header-cta" href="../index.html#contact">Programare</a>
      <button class="burger" type="button" aria-expanded="false" aria-controls="drawer" aria-label="Deschide meniul">
        <span></span><span></span><span></span>
      </button>
    </div>
  </div>
</header>

<div class="drawer" id="drawer" aria-hidden="true">
  <nav aria-label="Navigație mobilă">
{drawer_nav}
  </nav>
  <div class="drawer__foot">
    <a class="btn" href="tel:{TEL}">
      <svg aria-hidden="true"><use href="#i-phone"></use></svg> {PHONE}
    </a>
    <p class="muted">Str. George Coșbuc nr. 25A, biroul 12<br>Clădirea Atrium, Baia Mare, Maramureș</p>
  </div>
</div>"""


def footer() -> str:
    col1 = "\n".join(
        f'          <li><a href="{a["slug"]}.html">{a["title"]}</a></li>' for a in AREAS[:5]
    )
    col2 = "\n".join(
        f'          <li><a href="{a["slug"]}.html">{a["title"]}</a></li>' for a in AREAS[5:]
    )
    return f"""
<footer class="site-footer footer">
  <div class="wrap">
    <div class="footer__grid">
      <div class="footer__about">
        {BRAND.format(href="../index.html")}
        <p>
          Cabinet individual de avocat înscris în Baroul Maramureș.
          Asistență juridică și reprezentare în fața instanțelor din Baia Mare
          și din întreg județul Maramureș.
        </p>
      </div>
      <div>
        <h3>Practică</h3>
        <ul>
{col1}
        </ul>
      </div>
      <div>
        <h3>Servicii</h3>
        <ul>
{col2}
        </ul>
      </div>
      <div>
        <h3>Contact</h3>
        <ul>
          <li><a href="tel:{TEL}">{PHONE}</a></li>
          <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
          <li><a href="{MAPS}" target="_blank" rel="noopener">Str. George Coșbuc 25A, biroul 12<br>Clădirea Atrium, Baia Mare</a></li>
          <li>Luni – Vineri, 09:00 – 17:00</li>
        </ul>
      </div>
    </div>
    <div class="footer__bottom">
      <p>© <span id="year">2026</span> Cabinet Avocat Onea Bogdan Ionuț. Toate drepturile rezervate.</p>
      <nav aria-label="Informații legale">
        <a href="../politica-confidentialitate.html">Confidențialitate</a>
        <a href="https://anpc.ro/ce-este-sal/" target="_blank" rel="noopener">ANPC – SAL</a>
        <a href="https://ec.europa.eu/consumers/odr" target="_blank" rel="noopener">SOL</a>
        <a href="https://www.unbr.ro/" target="_blank" rel="noopener">UNBR</a>
      </nav>
    </div>
  </div>
</footer>

<div class="fab">
  <button type="button" id="toTop" aria-label="Înapoi sus">
    <svg aria-hidden="true"><use href="#i-chevron-up"></use></svg>
  </button>
  <a href="tel:{TEL}" aria-label="Sunați la {PHONE}">
    <svg aria-hidden="true"><use href="#i-phone"></use></svg>
  </a>
</div>"""


def jsonld(a: dict) -> str:
    data = {
        "@context": "https://schema.org",
        "@type": "Service",
        "serviceType": a["title"],
        "name": f'{a["title"]} — Cabinet Avocat Onea Bogdan Ionuț',
        "description": a["metaDesc"],
        "areaServed": {"@type": "AdministrativeArea", "name": "Județul Maramureș"},
        "provider": {
            "@type": "Attorney",
            "name": "Cabinet Avocat Onea Bogdan Ionuț",
            "telephone": TEL,
            "email": EMAIL,
            "url": "https://avocatoneabogdan.ro/",
            "address": {
                "@type": "PostalAddress",
                "streetAddress": "Str. George Coșbuc nr. 25A, biroul 12, Clădirea Atrium",
                "addressLocality": "Baia Mare",
                "addressRegion": "Maramureș",
                "postalCode": "430222",
                "addressCountry": "RO",
            },
        },
    }
    return json.dumps(data, ensure_ascii=False, indent=2)


def page(a: dict) -> str:
    related = [BY_SLUG[s] for s in a["related"] if s in BY_SLUG]
    related_html = "\n".join(
        f"""      <a class="related__item" href="{r['slug']}.html">
        <span>Arie de practică</span>
        <h3>{r['title']}</h3>
      </a>"""
        for r in related
    )

    return f"""<!DOCTYPE html>
<html lang="ro">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{a['metaTitle']}</title>
<meta name="description" content="{a['metaDesc']}">
<meta name="theme-color" content="#070b11">
<link rel="canonical" href="https://avocatoneabogdan.ro/servicii/{a['slug']}.html">
<meta property="og:type" content="article">
<meta property="og:locale" content="ro_RO">
<meta property="og:title" content="{a['metaTitle']}">
<meta property="og:description" content="{a['metaDesc']}">
<link rel="icon" href="{FAVICON}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,300;0,400;0,500;0,600;1,300;1,400&family=Inter:wght@300;400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../assets/css/style.css">
<script type="application/ld+json">
{jsonld(a)}
</script>
</head>
<body>

<a class="skip-link" href="#main">Sari la conținutul principal</a>

{SPRITE}
{header()}

<main id="main">

<section class="page-hero">
  <div class="wrap">
    <nav class="breadcrumb" aria-label="Firimituri de pâine">
      <a href="../index.html">Acasă</a> <span>/</span>
      <a href="../index.html#practica">Arii de practică</a> <span>/</span>
      {a['title']}
    </nav>
    <svg class="page-hero__icon" viewBox="0 0 24 24" aria-hidden="true"><use href="#{a['icon']}"></use></svg>
    <h1>{a['h1']}</h1>
    <p>{a['lead']}</p>
  </div>
</section>

<section class="section">
  <div class="wrap article__grid">
    <article class="prose" data-reveal>
{a['body'].strip()}
    </article>

    <aside class="aside-card" data-reveal>
      <h3>Discutați situația dumneavoastră</h3>
      <p>Fiecare dosar are particularitățile lui. O primă discuție lămurește dacă există un termen care curge și care sunt pașii următori.</p>
      <a class="btn btn--block" href="../index.html#contact">
        Programează o consultanță
        <svg aria-hidden="true"><use href="#i-arrow"></use></svg>
      </a>
      <div class="aside-contact">
        <a href="tel:{TEL}"><svg aria-hidden="true"><use href="#i-phone"></use></svg> {PHONE}</a>
        <a href="mailto:{EMAIL}"><svg aria-hidden="true"><use href="#i-mail"></use></svg> {EMAIL}</a>
        <a href="{MAPS}" target="_blank" rel="noopener"><svg aria-hidden="true"><use href="#i-pin"></use></svg> Str. George Coșbuc 25A, Baia Mare</a>
      </div>
    </aside>
  </div>
</section>

<section class="section section--ivory">
  <div class="wrap">
    <div class="section-head" data-reveal>
      <p class="eyebrow">Arii conexe</p>
      <h2 class="h-section">Vă poate interesa și</h2>
    </div>
    <div class="related__grid" data-reveal-stagger>
{related_html}
      <a class="related__item" href="../index.html#practica">
        <span>Toate domeniile</span>
        <h3>Vezi lista completă</h3>
      </a>
    </div>
  </div>
</section>

<section class="cta-band">
  <div class="wrap cta-band__inner" data-reveal>
    <div>
      <h2>Aveți un termen apropiat sau un act pe care nu îl înțelegeți?</h2>
      <p>Un telefon de cinci minute poate lămuri dacă situația este urgentă și ce trebuie făcut imediat.</p>
    </div>
    <a class="btn" href="tel:{TEL}">
      <svg aria-hidden="true"><use href="#i-phone"></use></svg>
      {PHONE}
    </a>
  </div>
</section>

</main>
{footer()}

<script src="../assets/js/main.js"></script>
</body>
</html>
"""


if __name__ == "__main__":
    for area in AREAS:
        (OUT / f"{area['slug']}.html").write_text(page(area), encoding="utf-8")
    print(f"Generate {len(AREAS)} pagini în servicii/")
