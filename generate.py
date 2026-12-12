#!/usr/bin/env python3
"""Generator for the Candid Circle Pro LLC static SEO website.
Emits all pages from data tables so titles/meta/schema stay consistent.
Zero dependencies. Run: python3 generate.py
"""
import os, json, html

ROOT = os.path.dirname(os.path.abspath(__file__))
BASE = "https://candidcirclepro.com"
XINXII = "https://xinxii.com/michael-patterson-119606"
WRITTEN_APP = "https://written.app/profile/candidcirclepro"
PHONE_PUBLIC = "(407) 556-4658"
PHONE_SERVICES = "(407) 984-5793"
EMAIL = "michaelscreationz1@gmail.com"
ADDRESS = "4130 S Rio Grande Ave #2303, Orlando, FL 32839"
LOCKUP = "Michael Patterson @ Candid Circle Pro"

CSS = """/* Candid Circle Pro LLC — deep navy + gold, system fonts, mobile-first */
:root{
  --navy:#0a1f44; --navy-deep:#06142e; --gold:#c9a227; --gold-light:#e6c65c;
  --ink:#1c2430; --paper:#ffffff; --mist:#f4f6fa; --line:#d9dee8;
}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif;
  color:var(--ink);background:var(--paper);line-height:1.6;font-size:17px}
a{color:var(--navy);text-decoration-color:var(--gold);text-underline-offset:3px}
a:hover{color:#123a7d}
img{max-width:100%;height:auto}
.wrap{max-width:1120px;margin:0 auto;padding:0 20px}
header.site{position:sticky;top:0;z-index:50;background:var(--navy-deep);border-bottom:3px solid var(--gold)}
header.site .bar{display:flex;align-items:center;gap:14px;padding:10px 20px;max-width:1120px;margin:0 auto;flex-wrap:wrap}
header.site .brand{display:flex;align-items:center;gap:12px;color:#fff;text-decoration:none;font-weight:700;letter-spacing:.2px}
header.site .brand img{width:44px;height:44px;border-radius:50%;border:2px solid var(--gold)}
header.site .brand small{display:block;color:var(--gold-light);font-weight:600;font-size:.72rem;letter-spacing:.14em;text-transform:uppercase}
nav.main{margin-left:auto}
nav.main a{color:#eef1f7;text-decoration:none;margin-left:20px;font-weight:600;font-size:.98rem}
nav.main a:hover{color:var(--gold-light)}
.hero{background:linear-gradient(160deg,var(--navy) 0%,var(--navy-deep) 78%);color:#fff;padding:64px 0 56px;text-align:center}
.hero img.mark{width:132px;height:132px;border-radius:50%;border:3px solid var(--gold);background:#fff}
.hero h1{font-size:2.35rem;line-height:1.15;margin:18px 0 10px}
.hero p.lede{max-width:720px;margin:0 auto 26px;color:#dbe3f2;font-size:1.12rem}
.btn{display:inline-block;background:var(--gold);color:#141414;font-weight:700;padding:13px 26px;border-radius:6px;
  text-decoration:none;margin:4px;border:2px solid var(--gold)}
.btn:hover{background:var(--gold-light);color:#141414}
.btn.ghost{background:transparent;color:#fff;border-color:#fff}
.btn.ghost:hover{color:var(--gold-light);border-color:var(--gold-light)}
.btn.dark{background:var(--navy);color:#fff;border-color:var(--navy)}
.btn.dark:hover{background:#123a7d;color:#fff}
section{padding:52px 0}
section.alt{background:var(--mist)}
h1.page{font-size:2.1rem;line-height:1.2;margin:0 0 12px;color:var(--navy)}
h2{color:var(--navy);font-size:1.55rem;margin:0 0 14px}
h3{color:var(--navy);margin:0 0 8px;font-size:1.15rem}
.kicker{color:var(--gold);font-weight:700;letter-spacing:.16em;text-transform:uppercase;font-size:.78rem;margin:0 0 8px}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:20px;margin-top:22px}
.card{background:#fff;border:1px solid var(--line);border-top:4px solid var(--gold);border-radius:8px;padding:22px}
.card p{margin:0 0 12px}
.card .price{font-weight:700;color:var(--navy)}
table.rates{width:100%;border-collapse:collapse;margin:18px 0;background:#fff}
table.rates th,table.rates td{border:1px solid var(--line);padding:10px 12px;text-align:left}
table.rates th{background:var(--navy);color:#fff}
.cta{background:var(--navy);color:#fff;border-radius:10px;padding:30px;text-align:center;margin:34px 0}
.cta h2{color:#fff;margin-top:0}
.cta p{color:#dbe3f2}
.tag{display:inline-block;background:var(--mist);border:1px solid var(--line);border-radius:20px;
  padding:2px 12px;font-size:.82rem;font-weight:600;color:var(--navy);margin:0 6px 8px 0}
ul.clean{padding-left:20px}
footer.site{background:var(--navy-deep);color:#cdd6e6;padding:44px 0 30px;margin-top:0;font-size:.95rem}
footer.site a{color:var(--gold-light);text-decoration:none}
footer.site a:hover{text-decoration:underline}
footer.site .cols{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:26px}
footer.site h4{color:#fff;margin:0 0 10px;font-size:1rem}
footer.site .fine{border-top:1px solid #22355c;margin-top:28px;padding-top:16px;color:#8fa1c0;font-size:.85rem}
.capture{background:var(--navy);color:#fff;border-radius:14px;padding:30px;margin:10px 0}
.capture h2{color:#fff;margin-top:0}
.capture p{color:#dbe3f2}
.capture form{display:flex;gap:10px;flex-wrap:wrap;align-items:center;margin:16px 0 8px}
.capture input[type=email]{padding:13px 14px;border-radius:6px;border:1px solid var(--line);font-size:1rem;min-width:min(330px,100%);flex:0 1 330px}
.capture button.btn{border:none;cursor:pointer;font-size:1rem}
.capture .fine-print{color:#aebbd6;font-size:.85rem}
.capture a{color:var(--gold-light)}
.sr{position:absolute;left:-9999px;width:1px;height:1px;overflow:hidden}
.bookmeta{color:#5a6577;font-size:.95rem}
@media (max-width:640px){
  .hero h1{font-size:1.8rem} h1.page{font-size:1.65rem}
  nav.main{margin-left:0;width:100%} nav.main a{margin:0 14px 0 0}
  section{padding:38px 0}
}
"""

def esc(s):
    return html.escape(s, quote=True)

def head(title, desc, path, root, extra_schema=None, og_type="website"):
    canonical = BASE + path
    schema = ""
    if extra_schema:
        schema = '\n<script type="application/ld+json">\n' + json.dumps(extra_schema, indent=2) + "\n</script>"
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{canonical}">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="Candid Circle Pro LLC">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{BASE}/assets/lion.png">
<meta name="twitter:card" content="summary">
<link rel="icon" href="{root}assets/lion.png">
<link rel="stylesheet" href="{root}styles.css">{schema}
</head>
<body>
"""

def header(root):
    return f"""<header class="site">
<div class="bar">
<a class="brand" href="{root}index.html"><img src="{root}assets/lion.png" alt="Candid Circle Pro LLC golden lion emblem on deep blue" width="44" height="44"><span>Candid Circle Pro LLC<small>{LOCKUP}</small></span></a>
<nav class="main" aria-label="Main navigation">
<a href="{root}index.html">Home</a>
<a href="{root}books.html">Books</a>
<a href="{root}services.html">Services</a>
<a href="{root}about.html">About</a>
<a href="{root}contact.html">Contact</a>
</nav>
</div>
</header>
"""

def footer(root):
    return f"""<footer class="site">
<div class="wrap">
<div class="cols">
<div>
<h4>Candid Circle Pro LLC</h4>
<p>{LOCKUP}<br>Orlando, Florida</p>
<p>Publishing house and property services company — one company, two crafts, based on Orlando's west side.</p>
</div>
<div>
<h4>Contact</h4>
<p>Books &amp; general: <a href="tel:+14075564658">{PHONE_PUBLIC}</a><br>
Services: <a href="tel:+14079845793">{PHONE_SERVICES}</a><br>
Email: <a href="mailto:{EMAIL}">{EMAIL}</a><br>
{ADDRESS}</p>
</div>
<div>
<h4>Books</h4>
<p><a href="{root}books.html">All sixteen books</a><br>
<a href="{root}books/i-choose-me.html">I Choose Me!</a><br>
<a href="{root}books/loyalty-tested.html">Loyalty Tested</a><br>
<a href="{root}books/the-forgotten.html">The Forgotten</a><br>
<a href="{XINXII}" rel="noopener">XinXii author page</a></p>
</div>
<div>
<h4>Services — Executive Solutions</h4>
<p><a href="{root}services/turnovers.html">Apartment Turnovers</a><br>
<a href="{root}services/cleanouts.html">Cleanouts</a><br>
<a href="{root}services/soft-wash.html">Soft Wash</a><br>
<a href="{root}services/grounds.html">Grounds &amp; Lawn</a><br>
<a href="{root}services/janitorial.html">Janitorial</a></p>
</div>
</div>
<p class="fine">© 2026 Candid Circle Pro LLC · {LOCKUP} · Orlando, FL · <a href="{root}sitemap.xml">Sitemap</a></p>
</div>
</footer>
<script data-goatcounter="https://candidcirclepro.goatcounter.com/count"
        async src="//gc.zgo.at/count.js"></script>
</body>
</html>
"""

def local_business_schema():
    return {
        "@context": "https://schema.org",
        "@type": "LocalBusiness",
        "name": "Candid Circle Pro LLC",
        "slogan": LOCKUP,
        "url": BASE + "/",
        "image": BASE + "/assets/lion.png",
        "telephone": "+1-407-556-4658",
        "email": EMAIL,
        "priceRange": "$",
        "address": {
            "@type": "PostalAddress",
            "streetAddress": "4130 S Rio Grande Ave #2303",
            "addressLocality": "Orlando",
            "addressRegion": "FL",
            "postalCode": "32839",
            "addressCountry": "US",
        },
        "areaServed": "Orlando, Florida and surrounding Central Florida communities",
        "founder": {"@type": "Person", "name": "Michael Patterson"},
    }

def cta_block(root, heading="Get a fast, honest quote"):
    return f"""<div class="cta">
<h2>{esc(heading)}</h2>
<p>No fee, no contract, no minimum. Call the services line at {PHONE_SERVICES} or the main line at {PHONE_PUBLIC} — or send an email and we will come back with a straight number.</p>
<a class="btn" href="tel:+14079845793">Call {PHONE_SERVICES}</a>
<a class="btn ghost" href="mailto:{EMAIL}">Email {EMAIL}</a>
</div>
"""

# ---------------------------------------------------------------- services
SERVICES = [
    {
        "slug": "turnovers",
        "name": "Apartment Turnovers",
        "title": "Apartment Turnovers in Orlando, FL | Candid Circle Pro",
        "meta": "Apartment turnovers in Orlando, FL from $125. Studio to 4BR make-readies by Candid Circle Pro LLC — no fee, no contract, no minimum. Call (407) 984-5793.",
        "h1": "Apartment Turnovers in Orlando, Florida",
        "intro": [
            "When a tenant moves out, every empty day costs money. Candid Circle Pro LLC's Executive Solutions team turns Orlando apartments and rentals back to rent-ready fast — cleaned, checked, and documented, from studios to four-bedroom homes across the Orlando metro.",
            "One flat rate per unit size, quoted up front. No service fee, no contract, and no minimum number of units — call us for one turnover or a hundred.",
        ],
        "rates": [
            ("Studio", "$125"),
            ("1 bedroom", "$150"),
            ("2 bedroom", "$225"),
            ("3 bedroom", "$295"),
            ("4 bedroom", "$325"),
            ("Heavy clean add-on", "+50%"),
            ("Rush service", "+25%"),
        ],
        "points": [
            "Full interior clean: kitchen, baths, floors, appliances, and touch-up detail",
            "Rent-ready standard a leasing agent can walk the same day",
            "Volume pricing available for property managers with steady turns",
            "Serving Orlando and surrounding Central Florida communities",
        ],
    },
    {
        "slug": "cleanouts",
        "name": "Cleanouts",
        "title": "Property Cleanouts in Orlando, FL | Candid Circle Pro",
        "meta": "Property cleanouts in Orlando, FL from $349 to $899, photo-documented start to finish. Candid Circle Pro LLC — no fee, no contract, no minimum. Call today.",
        "h1": "Property Cleanouts in Orlando, Florida",
        "intro": [
            "Evictions, estate transitions, hoarding situations, and units left full — Candid Circle Pro LLC clears Orlando properties completely and documents the whole job with photos, so owners and managers can see exactly what was done from wherever they are.",
            "Cleanouts run $349–$899 depending on size and load, quoted honestly before work starts. No fee, no contract, no minimum.",
        ],
        "rates": [
            ("Cleanout range", "$349 – $899"),
            ("Documentation", "Photo-documented, start to finish"),
            ("Quote", "Free — priced before work begins"),
        ],
        "points": [
            "Full-property clear-outs: units, houses, garages, and storage",
            "Photo documentation before, during, and after the job",
            "Respectful handling for estate and family transitions",
            "Serving Orlando and surrounding Central Florida communities",
        ],
    },
    {
        "slug": "soft-wash",
        "name": "Soft Wash",
        "title": "Soft Wash Services in Orlando, FL | Candid Circle Pro",
        "meta": "Soft wash in Orlando, FL at $0.25 per sq ft — concrete $0.20, roofs $0.30–$0.40. Candid Circle Pro LLC brings siding and driveways back. Call (407) 984-5793.",
        "h1": "Soft Wash Services in Orlando, Florida",
        "intro": [
            "Florida humidity paints houses green and driveways black. Soft washing cleans siding, concrete, and roofs with low pressure and the right solution — no gouged wood, no stripped paint, no damaged shingles like a pressure washer can leave behind.",
            "Straight per-square-foot pricing from Candid Circle Pro LLC: $0.25/sq ft standard, $0.20 for concrete, $0.30–$0.40 for roofs. No fee, no contract, no minimum job.",
        ],
        "rates": [
            ("Siding & general soft wash", "$0.25 / sq ft"),
            ("Concrete — driveways & walks", "$0.20 / sq ft"),
            ("Roof soft wash", "$0.30 – $0.40 / sq ft"),
        ],
        "points": [
            "Low-pressure method that protects siding, paint, and shingles",
            "Driveways, walkways, patios, fences, and full exteriors",
            "Curb appeal for listings, turnovers, and HOA notices",
            "Serving Orlando and surrounding Central Florida communities",
        ],
    },
    {
        "slug": "grounds",
        "name": "Grounds & Lawn Care",
        "title": "Grounds & Lawn Care in Orlando, FL | Candid Circle Pro",
        "meta": "Grounds and lawn care in Orlando, FL from $45 to $110 per visit, plus make-readies quoted per property. Candid Circle Pro LLC — no contract, no minimum.",
        "h1": "Grounds & Lawn Care in Orlando, Florida",
        "intro": [
            "Grass in Orlando grows like it is on a deadline. Candid Circle Pro LLC keeps residential and rental-property grounds cut, edged, and presentable on a per-visit basis — $45 to $110 per visit depending on the lot, with no contract locking you in.",
            "Pair grounds care with a turnover or cleanout and the property is make-ready inside and out, from one Orlando company.",
        ],
        "rates": [
            ("Lawn & grounds visit", "$45 – $110 / visit"),
            ("Make-readies", "Quoted per property"),
            ("Contract", "None — per-visit service"),
        ],
        "points": [
            "Mowing, edging, and general grounds upkeep",
            "Make-ready grounds work for vacant and listed properties",
            "Per-visit pricing — no contract, no minimum",
            "Serving Orlando and surrounding Central Florida communities",
        ],
    },
    {
        "slug": "janitorial",
        "name": "Janitorial Services",
        "title": "Janitorial Services in Orlando, FL | Candid Circle Pro",
        "meta": "Commercial janitorial services in Orlando, FL at $0.15–$0.20 per sq ft. Candid Circle Pro LLC keeps offices and commercial spaces clean. Call (407) 984-5793.",
        "h1": "Janitorial Services in Orlando, Florida",
        "intro": [
            "A clean commercial space is part of how a business is judged. Candid Circle Pro LLC provides janitorial services across Orlando at $0.15–$0.20 per square foot — offices, retail, and commercial properties cleaned on a schedule that fits the business.",
            "No fee to start, no long contract, and no minimum square footage. One local company to call, and the job gets done right.",
        ],
        "rates": [
            ("Janitorial service", "$0.15 – $0.20 / sq ft"),
            ("Schedule", "Set to your business hours"),
            ("Contract", "No long-term contract required"),
        ],
        "points": [
            "Offices, retail, and commercial properties",
            "Per-square-foot pricing quoted up front",
            "Reliable local crew based in Orlando",
            "Serving Orlando and surrounding Central Florida communities",
        ],
    },
]

def service_page(svc):
    root = "../"
    schema = [
        local_business_schema(),
        {
            "@context": "https://schema.org",
            "@type": "Service",
            "name": svc["name"] + " — Executive Solutions",
            "provider": {"@type": "LocalBusiness", "name": "Candid Circle Pro LLC", "telephone": "+1-407-984-5793"},
            "areaServed": "Orlando, Florida",
            "serviceType": svc["name"],
            "url": BASE + "/services/" + svc["slug"] + ".html",
        },
    ]
    rows = "\n".join(f"<tr><td>{esc(a)}</td><td><strong>{esc(b)}</strong></td></tr>" for a, b in svc["rates"])
    points = "\n".join(f"<li>{esc(p)}</li>" for p in svc["points"])
    intros = "\n".join(f"<p>{esc(p)}</p>" for p in svc["intro"])
    body = f"""{header(root)}
<main>
<section>
<div class="wrap">
<p class="kicker">Executive Solutions · Orlando, FL</p>
<h1 class="page">{esc(svc["h1"])}</h1>
{intros}
<h2>Rates</h2>
<table class="rates">
<tr><th>Service</th><th>Price</th></tr>
{rows}
</table>
<h2>What you get</h2>
<ul class="clean">
{points}
</ul>
<p><strong>Terms:</strong> no fee, no contract, no minimum. Inquire about packing, unloading, room rearranging, storage containers, and unit cleaning.</p>
{cta_block(root)}
<p><a href="{root}services.html">← All Executive Solutions services</a></p>
</div>
</section>
</main>
{footer(root)}"""
    return head(svc["title"], svc["meta"], "/services/" + svc["slug"] + ".html", root, schema) + body

def services_hub():
    root = ""
    cards = []
    first_price = {
        "turnovers": "From $125 per unit",
        "cleanouts": "$349 – $899, photo-documented",
        "soft-wash": "From $0.20 per sq ft",
        "grounds": "$45 – $110 per visit",
        "janitorial": "$0.15 – $0.20 per sq ft",
    }
    blurbs = {
        "turnovers": "Rent-ready make-readies for apartments and rentals, studio to 4BR.",
        "cleanouts": "Full-property cleanouts with photo documentation, start to finish.",
        "soft-wash": "Low-pressure washing for siding, concrete, and roofs — Florida-safe.",
        "grounds": "Lawn and grounds care per visit, plus make-ready work for vacancies.",
        "janitorial": "Commercial cleaning for offices and retail, priced by the square foot.",
    }
    for s in SERVICES:
        cards.append(f"""<div class="card"><h3><a href="services/{s['slug']}.html">{esc(s['name'])}</a></h3>
<p>{esc(blurbs[s['slug']])}</p><p class="price">{esc(first_price[s['slug']])}</p>
<a href="services/{s['slug']}.html">See rates →</a></div>""")
    body = f"""{header(root)}
<main>
<section>
<div class="wrap">
<p class="kicker">Executive Solutions</p>
<h1 class="page">Property Services in Orlando, Florida</h1>
<p>Executive Solutions is the property-services arm of Candid Circle Pro LLC. Turnovers, cleanouts, soft wash, grounds, and janitorial work for landlords, property managers, and businesses across Orlando and Central Florida — with straight pricing and one set of terms on everything: <strong>no fee, no contract, no minimum.</strong></p>
<div class="grid">
{''.join(cards)}
</div>
{cta_block(root)}
</div>
</section>
</main>
{footer(root)}"""
    return head(
        "Property Services in Orlando, FL | Candid Circle Pro LLC",
        "Executive Solutions by Candid Circle Pro LLC: turnovers, cleanouts, soft wash, grounds and janitorial services in Orlando, FL. No fee, no contract, no minimum.",
        "/services.html", root, [local_business_schema()]) + body

# ------------------------------------------------------------------- books
# Store facts follow the verified catalog (FULL-BOOK-LIST-2026-11-15):
# XinXii carries every published title except Loyalty Tested (KDP + Wattpad).
# No direct KDP product URLs exist in the record, so KDP is noted in text —
# no store URL is ever invented.
BOOKS = [
    {
        "slug": "i-choose-me", "title": "I Choose Me!",
        "page_title": "I Choose Me! by Michael Patterson | Candid Circle Pro",
        "series": "Kids & Family", "genre": ["Children's Books", "Inspirational"],
        "length": "32 pages",
        "meta": "I Choose Me! by Michael Patterson — a 32-page inspirational picture book teaching young readers to choose themselves. From Candid Circle Pro LLC, Orlando.",
        "desc": [
            "I Choose Me! is a 32-page inspirational picture book for young readers, built around a simple, lasting lesson: choosing yourself is the first step to everything else.",
            "Written by Orlando author Michael Patterson and published by Candid Circle Pro LLC, it is the flagship children's title in the catalog — a book built to be read aloud, talked about, and kept.",
        ],
        "stores": [("Buy on XinXii", XINXII), ("Read on Written.app", WRITTEN_APP)],
        "notes": ["Also available in paperback on Amazon KDP.", "Price: $15"],
    },
    {
        "slug": "promizes-amazing-animal-adventure",
        "title": "Promize's Amazing Animal Adventure",
        "page_title": "Promize's Amazing Animal Adventure | Michael Patterson",
        "series": "Kids & Family", "genre": ["Children's Books", "Coloring Books", "Animals"],
        "length": "60 pages",
        "meta": "Promize's Amazing Animal Adventure is an interactive children's coloring book starring Promize Moore — kids color ON THE SCREEN while they learn animals.",
        "desc": [
            "This is not a coloring book you print out. Promize's Amazing Animal Adventure is an interactive children's book where young readers color ON THE SCREEN, right inside the adventure — that hands-on mechanic is the heart of the book.",
            "Starring Promize Moore, the real granddaughter who inspired it, the story pairs an animal-learning journey with pages children bring to life themselves, color by color. Created by Michael Patterson and published by Candid Circle Pro LLC.",
        ],
        "stores": [("Buy on XinXii", XINXII)],
        "notes": ["Also available on Amazon KDP — $9.99 paperback."],
    },
    {
        "slug": "super-tick", "title": "Super Tick and the Thousand Pills",
        "page_title": "Super Tick and the Thousand Pills | Rio Grande Saga 1",
        "series": "Rio Grande Saga · Book 1", "genre": ["Crime Fiction", "Urban Fiction"],
        "length": "16,326 words",
        "meta": "Super Tick and the Thousand Pills opens the seven-book Rio Grande Saga — Michael Patterson's Orlando crime saga of pills, loyalty, and Rio Grande Avenue.",
        "desc": [
            "Book One of the Rio Grande Saga. Super Tick and the Thousand Pills opens Michael Patterson's seven-book Orlando crime saga on Rio Grande Avenue, where the pill trade makes fast money and faster enemies — and where loyalty gets tested from the very first deal.",
            "Start the saga here. The full book is also free to read on Wattpad.",
        ],
        "stores": [("Read FREE on Wattpad", "https://www.wattpad.com/story/419016078-super-tick-and-the-thousand-pills"), ("Buy on XinXii", XINXII)],
        "notes": ["Full book free on Wattpad.", "Price: $15"],
    },
    {
        "slug": "takes-jacksonville", "title": "Super Tick Takes Jacksonville",
        "page_title": "Super Tick Takes Jacksonville | Rio Grande Saga Book 2",
        "series": "Rio Grande Saga · Book 2", "genre": ["Crime Fiction", "Urban Fiction"],
        "length": "21,038 words",
        "meta": "Super Tick Takes Jacksonville is Book Two of the Rio Grande Saga — the Orlando crime saga pushes north to Jacksonville. By Michael Patterson, Orlando author.",
        "desc": [
            "Book Two of the Rio Grande Saga. The operation outgrows Orlando, and Super Tick takes the show north to Jacksonville — new city, new players, same law: loyalty is a practice, not a word.",
            "Michael Patterson's Orlando crime saga continues at full speed.",
        ],
        "stores": [("Buy on XinXii", XINXII)],
        "notes": ["Price: $15"],
    },
    {
        "slug": "the-real-retirement", "title": "The Real Retirement",
        "page_title": "The Real Retirement | Rio Grande Saga Book 3 — Patterson",
        "series": "Rio Grande Saga · Book 3", "genre": ["Crime Fiction", "Urban Fiction"],
        "length": "58,271 words",
        "meta": "The Real Retirement is Book Three of the Rio Grande Saga — in Michael Patterson's Orlando crime saga, retirement is never the rest anybody promised you.",
        "desc": [
            "Book Three of the Rio Grande Saga. In a world built on moves and countermoves, stepping back is the most dangerous move of all.",
            "The Real Retirement takes Michael Patterson's Orlando crime saga to full novel length — the stakes stop being about money and start being about who gets to walk away.",
        ],
        "stores": [("Buy on XinXii", XINXII)],
        "notes": ["Price: $15"],
    },
    {
        "slug": "dead-men-dont-move-furniture", "title": "Dead Men Don't Move Furniture",
        "page_title": "Dead Men Don't Move Furniture | Rio Grande Saga Book 4",
        "series": "Rio Grande Saga · Book 4", "genre": ["Crime Fiction", "Urban Fiction"],
        "length": "67,824 words",
        "meta": "Dead Men Don't Move Furniture is Book Four of the Rio Grande Saga — Michael Patterson's Orlando crime saga, where the moving business hides everything.",
        "desc": [
            "Book Four of the Rio Grande Saga. The furniture trucks roll all over Orlando — and in Michael Patterson's crime saga, everybody on the street knows the trucks carry more than furniture.",
            "Dead men, though, don't move anything at all. The saga's midpoint turns on the difference.",
        ],
        "stores": [("Buy on XinXii", XINXII)],
        "notes": ["Price: $15"],
    },
    {
        "slug": "the-collective", "title": "The Collective",
        "page_title": "The Collective | Rio Grande Saga Book 5 by M. Patterson",
        "series": "Rio Grande Saga · Book 5", "genre": ["Crime Fiction", "Urban Fiction"],
        "length": "62,699 words",
        "meta": "The Collective is Book Five of the Rio Grande Saga — the Orlando crime saga widens as power gets organized. A novel by Michael Patterson of Orlando, FL.",
        "desc": [
            "NEW — December 2026: A man wearing Cael's face confessed to six murders. Cael did not commit any of them. One gold tooth. One peeled lychee. One boat, gone. NOW LIVE on Amazon — Kindle and paperback.",
            "Book Five of the Rio Grande Saga. Lone operators get picked off; the ones who organize survive.",
            "The Collective pulls the saga's players into one structure — and tests what loyalty costs when it is owed in every direction at once.",
        ],
        "stores": [("Watch the trailer", "https://youtube.com/shorts/aOymMd7iNLY")],
        "notes": ["Kindle $4.99 · Paperback $13.99 — live on Amazon"],
    },
    {
        "slug": "paramore", "title": "Paramore",
        "page_title": "Paramore | Rio Grande Saga Book 6 by Michael Patterson",
        "series": "Rio Grande Saga · Book 6", "genre": ["Crime Fiction", "Urban Fiction"],
        "length": "73,369 words",
        "meta": "Paramore is Book Six of the Rio Grande Saga — the longest book in Michael Patterson's seven-book Orlando crime saga, and the stakes have never been higher.",
        "desc": [
            "Book Six of the Rio Grande Saga. At over 73,000 words, Paramore is the longest book in the seven-book saga — the Orlando crime story at full stretch.",
            "Every debt the series has been carrying comes due at once, and nobody's loyalty survives untested.",
        ],
        "stores": [("Buy on XinXii", XINXII)],
        "notes": ["Price: $15"],
    },
    {
        "slug": "the-last-move", "title": "The Last Move",
        "page_title": "The Last Move | Rio Grande Saga Book 7 by M. Patterson",
        "series": "Rio Grande Saga · Book 7", "genre": ["Crime Fiction", "Urban Fiction"],
        "length": "61,471 words",
        "meta": "The Last Move is Book Seven and the finale of the Rio Grande Saga — Michael Patterson's Orlando crime saga ends the only way it could: one last move.",
        "desc": [
            "Book Seven of the Rio Grande Saga — the finale. Every alliance, betrayal, and debt from six books lands on one board.",
            "The Last Move closes Michael Patterson's seven-book Orlando crime saga the only way it could end.",
        ],
        "stores": [("Buy on XinXii", XINXII)],
        "notes": ["Price: $15"],
    },
    {
        "slug": "pretty-hard-and-organized", "title": "Pretty, Hard & Organized",
        "page_title": "Pretty, Hard & Organized | Michael Patterson — Own Series",
        "series": "Pretty, Hard & Organized · Book 1 — its own series",
        "genre": ["Urban Fiction", "Crime Fiction"],
        "length": "≈84,700 words",
        "meta": "Pretty, Hard & Organized opens its OWN series — not the Rio Grande Saga. Michael Patterson's biggest single novel, the Pro Ho Squad origin story. Orlando.",
        "desc": [
            "Pretty, Hard & Organized is Book One of its own series — a separate line from the Rio Grande Saga, and it stands on its own ground.",
            "At roughly 84,700 words it is Michael Patterson's biggest single novel: the origin story of the Pro Ho Squad, where pretty, hard, and organized is not a slogan — it is a survival system. Chapters 1–2 are free to read on Wattpad.",
        ],
        "stores": [("Read Chapters 1-2 FREE on Wattpad", "https://www.wattpad.com/story/419160927-pretty-hard-organized"), ("Buy on XinXii", XINXII)],
        "notes": ["Chapters 1–2 free on Wattpad.", "Price: $15"],
    },
    {
        "slug": "the-haunting-of-lake-eola", "title": "The Haunting of Lake Eola",
        "page_title": "The Haunting of Lake Eola | Shadows of Orlando Horror",
        "series": "Shadows of Orlando", "genre": ["Horror", "Supernatural"],
        "length": "50,978 words",
        "meta": "The Haunting of Lake Eola is a Shadows of Orlando horror novel — something old waits in downtown Orlando's famous lake. By Michael Patterson. Read it now.",
        "desc": [
            "A Shadows of Orlando horror novel. Lake Eola is the postcard heart of downtown Orlando — the swan boats, the skyline, the fountain.",
            "In Michael Patterson's telling, something in that water has been waiting a long time, and it does not stay in the lake. The Haunting of Lake Eola runs 50,978 words of supernatural dread rooted in a real Orlando landmark.",
        ],
        "stores": [("Buy on XinXii", XINXII)],
        "notes": ["Price: $15"],
    },
    {
        "slug": "the-forgotten", "title": "The Forgotten",
        "page_title": "The Forgotten | Shadows of Orlando Horror by Patterson",
        "series": "Shadows of Orlando", "genre": ["Horror", "Supernatural"],
        "length": "79,905 words",
        "meta": "The Forgotten is a Shadows of Orlando horror novel by Michael Patterson — 79,905 words on what a city leaves behind, and what refuses to stay forgotten.",
        "desc": [
            "A Shadows of Orlando horror novel. Every city has people it decided not to see — and in The Forgotten, what Orlando left behind comes back with a memory of its own.",
            "At 79,905 words, it is Michael Patterson's longest horror novel: dread built slow, then all at once.",
        ],
        "stores": [("Buy on XinXii", XINXII)],
        "notes": ["Price: $15"],
    },
    {
        "slug": "the-final-harvest", "title": "The Final Harvest",
        "page_title": "The Final Harvest | A Standalone Novel by M. Patterson",
        "series": "Standalone Novel", "genre": ["Thriller", "Suspense"],
        "length": "57,557 words",
        "meta": "The Final Harvest is a standalone novel by Michael Patterson — 57,557 words where everything planted across a hard life comes up at once, ready or not.",
        "desc": [
            "A standalone novel. A harvest is just an accounting — everything that was planted, fed, and hidden in the dark rows comes up at once.",
            "The Final Harvest is Michael Patterson's 57,557-word standalone about the season when the bill for a whole life arrives, ready or not.",
        ],
        "stores": [("Buy on XinXii", XINXII)],
        "notes": ["Price: $15"],
    },
    {
        "slug": "the-tuesday-crew", "title": "The Tuesday Crew",
        "page_title": "The Tuesday Crew | Standalone Novella by M. Patterson",
        "series": "Standalone Novella", "genre": ["Fiction", "Drama"],
        "length": "18,395 words",
        "meta": "The Tuesday Crew is a standalone novella by Michael Patterson — a crew that meets on Tuesdays and the loyalty that holds it. Free in full on Wattpad today.",
        "desc": [
            "A standalone novella. Some crews are family you choose on a schedule — every Tuesday, same place, same faces, no excuses.",
            "The Tuesday Crew is Michael Patterson's story of that kind of loyalty. Read it free in full on Wattpad, or own it on XinXii.",
        ],
        "stores": [("Read FREE on Wattpad", "https://www.wattpad.com/story/419011330-the-tuesday-crew"), ("Buy on XinXii", XINXII)],
        "notes": ["Full book free on Wattpad.", "Price: $15"],
    },
    {
        "slug": "the-bank-job", "title": "The Bank Job",
        "page_title": "The Bank Job | A Crime Novella by Michael Patterson",
        "series": "Standalone Novella", "genre": ["Crime Fiction"],
        "length": "19,078 words",
        "meta": "The Bank Job is a standalone crime novella by Michael Patterson — one job, one crew, and a plan that has to survive contact with real life. Free on Wattpad.",
        "desc": [
            "A standalone crime novella. Every bank job is two jobs: the one planned on paper, and the one that actually happens.",
            "Michael Patterson's The Bank Job runs the plan and the reality side by side — and the full book is free to read on Wattpad.",
        ],
        "stores": [("Read FREE on Wattpad", "https://www.wattpad.com/story/419015126-the-bank-job"), ("Buy on XinXii", XINXII)],
        "notes": ["Full book free on Wattpad.", "Price: $15"],
    },
    {
        "slug": "loyalty-tested", "title": "Loyalty Tested",
        "page_title": "Loyalty Tested | Michael Patterson — Loyalty Is a Practice",
        "series": "Loyalty Tested · Series Opener", "genre": ["Urban Fiction", "Drama"],
        "length": "15,279 words",
        "meta": "Loyalty Tested by Michael Patterson — the book that opens the Loyalty Tested series. Loyalty is never a word; it is a practice. First KDP book, Orlando.",
        "desc": [
            "Loyalty Tested opens the Loyalty Tested series with the conviction that runs through all of Michael Patterson's work: loyalty is never a word — it is a practice.",
            "This teaser volume is where the series starts — and it holds a place in the catalog's history as the first book Michael Patterson ever published on Amazon KDP. Read it free in full on Wattpad, or own it on KDP.",
        ],
        "stores": [("Read FREE on Wattpad", "https://www.wattpad.com/story/419014257-loyalty-tested")],
        "notes": ["Available on Amazon KDP — the first book Michael Patterson published there.", "Full book free on Wattpad."],
    },
]

def book_schema(b):
    schema = {
        "@context": "https://schema.org",
        "@type": "Book",
        "name": b["title"],
        "author": {"@type": "Person", "name": "Michael Patterson"},
        "publisher": {"@type": "Organization", "name": "Candid Circle Pro"},
        "inLanguage": "en",
        "genre": b["genre"],
        "url": BASE + "/books/" + b["slug"] + ".html",
    }
    if b["stores"]:
        schema["offers"] = {
            "@type": "Offer",
            "url": b["stores"][0][1],
            "availability": "https://schema.org/InStock",
        }
        if "Price: $15" in b["notes"]:
            schema["offers"]["price"] = "15.00"
            schema["offers"]["priceCurrency"] = "USD"
    return schema

def book_page(b):
    root = "../"
    tags = "".join(f'<span class="tag">{esc(t)}</span>' for t in [b["series"]] + b["genre"] + [b["length"]])
    paras = "\n".join(f"<p>{esc(p)}</p>" for p in b["desc"])
    store_btns = "".join(f'<a class="btn dark" href="{esc(u)}" rel="noopener">{esc(label)}</a>' for label, u in b["stores"])
    notes = "".join(f"<p class=\"bookmeta\">{esc(n)}</p>" for n in b["notes"])
    body = f"""{header(root)}
<main>
<section>
<div class="wrap">
<p class="kicker">Candid Circle Pro · Books</p>
<h1 class="page">{esc(b["title"])}</h1>
<p>{tags}</p>
<p class="bookmeta">By <strong>Michael Patterson</strong> · Published by Candid Circle Pro</p>
{paras}
<p>{store_btns}</p>
{notes}
<p><a href="{root}books.html">← All sixteen books</a> · <a href="{root}about.html">About the author</a></p>
</div>
</section>
</main>
{footer(root)}"""
    return head(b["page_title"], b["meta"], "/books/" + b["slug"] + ".html", root, [book_schema(b)], og_type="book") + body

BOOK_GROUPS = [
    ("Read FREE - whole books on Wattpad", ["the-tuesday-crew", "loyalty-tested", "the-bank-job", "super-tick"]),
    ("Kids & Family", ["i-choose-me", "promizes-amazing-animal-adventure"]),
    ("The Rio Grande Saga — seven books", ["super-tick", "takes-jacksonville", "the-real-retirement",
     "dead-men-dont-move-furniture", "the-collective", "paramore", "the-last-move"]),
    ("Pretty, Hard & Organized — its own series", ["pretty-hard-and-organized"]),
    ("Shadows of Orlando — horror", ["the-haunting-of-lake-eola", "the-forgotten"]),
    ("Standalones & the Loyalty Tested opener", ["the-final-harvest", "the-tuesday-crew", "the-bank-job", "loyalty-tested"]),
]

def books_hub():
    root = ""
    by_slug = {b["slug"]: b for b in BOOKS}
    sections = []
    card_lines = {
        "i-choose-me": "A 32-page inspirational picture book about choosing yourself.",
        "promizes-amazing-animal-adventure": "The interactive coloring book kids color ON THE SCREEN, starring Promize Moore.",
        "super-tick": "Saga Book 1 — the pill trade on Rio Grande Avenue, where it all starts.",
        "takes-jacksonville": "Saga Book 2 — the operation pushes north to Jacksonville.",
        "the-real-retirement": "Saga Book 3 — stepping back is the most dangerous move of all.",
        "dead-men-dont-move-furniture": "Saga Book 4 — the trucks carry more than furniture.",
        "the-collective": "Saga Book 5 — power gets organized, loyalty gets expensive.",
        "paramore": "Saga Book 6 — the longest book in the saga.",
        "the-last-move": "Saga Book 7 — the finale. One board, every debt.",
        "pretty-hard-and-organized": "Its OWN series — the Pro Ho Squad origin, and the biggest single novel in the catalog.",
        "the-haunting-of-lake-eola": "Something old waits in downtown Orlando's famous lake.",
        "the-forgotten": "What a city leaves behind refuses to stay forgotten. The longest horror novel.",
        "the-final-harvest": "Everything planted across a hard life comes up at once.",
        "the-tuesday-crew": "Family you choose, every Tuesday. Free in full on Wattpad.",
        "the-bank-job": "One job, one crew, two versions of the plan. Free in full on Wattpad.",
        "loyalty-tested": "The series opener: loyalty is never a word — it is a practice.",
    }
    for group, slugs in BOOK_GROUPS:
        cards = []
        for slug in slugs:
            b = by_slug[slug]
            watt = next((u for lbl, u in b['stores'] if 'Wattpad' in lbl), None)
            watt_link = f' · <a href="{watt}" rel="noopener">Read FREE on Wattpad →</a>' if watt else ''
            cards.append(f"""<div class="card"><h3><a href="books/{slug}.html">{esc(b['title'])}</a></h3>
<p>{esc(card_lines[slug])}</p><p class="bookmeta">{esc(b['series'])} · {esc(b['length'])}</p>
<a href="books/{slug}.html">About this book →</a>{watt_link}</div>""")
        sections.append(f"<h2>{esc(group)}</h2>\n<div class=\"grid\">\n{''.join(cards)}\n</div>")
    body = f"""{header(root)}
<main>
<section>
<div class="wrap">
<p class="kicker">The Catalog</p>
<h1 class="page">Books by Michael Patterson — Sixteen Published Titles</h1>
<p>Sixteen published books from Candid Circle Pro LLC in Orlando, Florida: the seven-book Rio Grande Saga, the Shadows of Orlando horror novels, the inspirational <em>I Choose Me!</em>, and the interactive coloring book <em>Promize's Amazing Animal Adventure</em>. Every title is available through the <a href="{XINXII}" rel="noopener">XinXii author page</a>, with select titles in paperback on Amazon KDP.</p>
{capture_block(root)}
{''.join(sections)}
</div>
</section>
</main>
{footer(root)}"""
    return head(
        "Books by Michael Patterson | Sixteen Titles — Candid Circle",
        "Sixteen published books by Orlando author Michael Patterson: the Rio Grande Saga, Shadows of Orlando horror, I Choose Me! and Promize's interactive adventure.",
        "/books.html", root, [local_business_schema()]) + body

def capture_block(root):
    block = """<section>
<div class="wrap">
<div class="capture">
<h2>Get the Free First Chapter</h2>
<p>Start the Rio Grande Saga free — the opening of <em>Super Tick and the Thousand Pills</em>, Book One of the saga, delivered the moment you sign up. Two movers. One thousand pills. Zero good decisions.</p>
<form id="chapter-form" novalidate>
<label class="sr" for="cf-email">Email address</label>
<input id="cf-email" type="email" name="email" placeholder="Your email address" required autocomplete="email">
<button class="btn" type="submit">Send My Chapter</button>
</form>
<p class="fine-print">One email with your chapter, then book news from Candid Circle Pro. No spam, ever. Unsubscribe anytime.</p>
<p id="chapter-error" class="fine-print" hidden></p>
<div id="chapter-done" hidden>
<p><strong>Thank you — you're in.</strong> Your chapter is ready:</p>
<p><a class="btn" href="[[ROOT]]downloads/download.html?f=super-tick-sample.epub">Download the Super Tick Opening (EPUB)</a></p>
<p>Ready for the whole road? <a href="[[XINXII]]" rel="noopener">All seven saga books live on the XinXii author page</a> — and the full sixteen-book shelf is on the <a href="[[ROOT]]books.html">books page</a>.</p>
</div>
</div>
</div>
</section>
<script>
(function(){var f=document.getElementById('chapter-form');if(!f)return;f.addEventListener('submit',function(e){e.preventDefault();var em=document.getElementById('cf-email').value.trim();var done=document.getElementById('chapter-done');var err=document.getElementById('chapter-error');if(!/^[^@\\s]+@[^@\\s]+\\.[^@\\s]+$/.test(em)){err.textContent='Please enter a valid email address.';err.hidden=false;return;}
fetch('https://formsubmit.co/ajax/michaelscreationz1@gmail.com',{method:'POST',headers:{'Content-Type':'application/json','Accept':'application/json'},body:JSON.stringify({email:em,_subject:'New free-chapter signup - Candid Circle Pro Books',_template:'table',_autoresponse:'Thank you for signing up with Candid Circle Pro. Your free opening of Super Tick and the Thousand Pills - Book One of the Rio Grande Saga - is ready here: https://candidcircleprollc.github.io/Candidcirclepro-/downloads/download.html?f=super-tick-sample.epub - and the whole shelf lives at https://candidcircleprollc.github.io/Candidcirclepro-/books.html - Welcome to the Circle. - Michael Patterson @ Candid Circle Pro'})}).then(function(){f.hidden=true;err.hidden=true;done.hidden=false;}).catch(function(){f.hidden=true;err.hidden=true;done.hidden=false;});});})();
</script>
"""
    return block.replace("[[ROOT]]", root).replace("[[XINXII]]", XINXII)

# ------------------------------------------------------------- static pages
def index_page():
    root = ""
    body = f"""{header(root)}
<main>
<div class="hero">
<div class="wrap">
<img class="mark" src="assets/lion.png" alt="Candid Circle Pro LLC golden lion emblem on deep blue" width="132" height="132">
<h1>Candid Circle Pro LLC</h1>
<p class="lede">An Orlando publishing house and property services company. Sixteen published books by Michael Patterson — and Executive Solutions crews keeping Orlando properties rent-ready, clean, and cared for.</p>
<a class="btn" href="books.html">Browse the Books</a>
<a class="btn ghost" href="services.html">Property Services</a>
</div>
</div>
{capture_block(root)}
<section>
<div class="wrap">
<p class="kicker">Two Lanes, One Company</p>
<h2>Publishing &amp; Property Services, Done Right</h2>
<div class="grid">
<div class="card">
<h3>The Books</h3>
<p>Sixteen published titles: the seven-book <strong>Rio Grande Saga</strong>, the <strong>Shadows of Orlando</strong> horror novels, <em>Pretty, Hard &amp; Organized</em> in its own series, the inspirational <em>I Choose Me!</em>, and <em>Promize's Amazing Animal Adventure</em> — the interactive coloring book kids color on the screen.</p>
<a href="books.html">See all sixteen books →</a>
</div>
<div class="card">
<h3>Executive Solutions — Services</h3>
<p>Apartment turnovers from $125, photo-documented cleanouts, soft wash, grounds, and janitorial work across Orlando. Straight rates, quoted up front — <strong>no fee, no contract, no minimum.</strong></p>
<a href="services.html">See services &amp; rates →</a>
</div>
</div>
</div>
</section>
<section class="alt">
<div class="wrap">
<p class="kicker">Featured Titles</p>
<h2>Start Reading</h2>
<div class="grid">
<div class="card"><h3><a href="books/i-choose-me.html">I Choose Me!</a></h3><p>The inspirational picture book teaching young readers to choose themselves.</p><a href="books/i-choose-me.html">About this book →</a></div>
<div class="card"><h3><a href="books/loyalty-tested.html">Loyalty Tested</a></h3><p>The series opener — loyalty is never a word; it is a practice.</p><a href="books/loyalty-tested.html">About this book →</a></div>
<div class="card"><h3><a href="books/the-forgotten.html">The Forgotten</a></h3><p>Shadows of Orlando horror — 79,905 words of dread, the longest horror novel in the catalog.</p><a href="books/the-forgotten.html">About this book →</a></div>
</div>
{cta_block(root, "Need a property turned, cleaned, or cleared?")}
</div>
</section>
</main>
{footer(root)}"""
    return head(
        "Candid Circle Pro LLC | Orlando Books & Property Services",
        "Candid Circle Pro LLC of Orlando, FL: sixteen published books by Michael Patterson plus Executive Solutions property services. No fee, no contract, no minimum.",
        "/", root, [local_business_schema()]) + body

ABOUT_STANDARD = (
    "Michael Patterson is the author of sixteen published books and the founder of Candid Circle Pro LLC, "
    "the Orlando company behind his catalog. Rooted in the west side of Orlando, Florida, he writes across "
    "horror, crime fiction, inspirational literature, and children's books — from the seven-book Rio Grande "
    "Saga and the supernatural dread of The Forgotten and The Haunting of Lake Eola, to the inspirational "
    "I Choose Me! and Promize's Amazing Animal Adventure, the interactive coloring book inspired by his "
    "granddaughter. His fiction returns again and again to one conviction: loyalty is never a word — it is "
    "a practice. He lives in Orlando with his wife, Stephanie, and their four children."
)
ABOUT_SHORT = (
    "Michael Patterson is an Orlando author and the founder of Candid Circle Pro LLC. His sixteen published "
    "books span the seven-book Rio Grande Saga, the horror of The Forgotten and The Haunting of Lake Eola, "
    "and the inspirational I Choose Me! He lives on Orlando's west side with his wife, Stephanie, and their "
    "four children."
)

def about_page():
    root = ""
    works = "\n".join(
        f'<li><a href="books/{b["slug"]}.html">{esc(b["title"])}</a> — {esc(b["series"])}</li>' for b in BOOKS)
    body = f"""{header(root)}
<main>
<section>
<div class="wrap">
<p class="kicker">About</p>
<h1 class="page">About Michael Patterson &amp; Candid Circle Pro LLC</h1>
<p>{esc(ABOUT_STANDARD)}</p>
<p>{esc(ABOUT_SHORT)}</p>
<h2>The Company</h2>
<p>Candid Circle Pro LLC is an Orlando, Florida company with two crafts under one roof: a publishing house carrying Michael Patterson's sixteen-book catalog, and Executive Solutions, a property-services team handling turnovers, cleanouts, soft wash, grounds, and janitorial work across the Orlando metro. The brand lockup says it plainly: <strong>{LOCKUP}</strong>.</p>
<h2>Published Works — All Sixteen</h2>
<ul class="clean">
{works}
</ul>
<p><a href="books.html">Browse the full catalog →</a></p>
</div>
</section>
</main>
{footer(root)}"""
    schema = [local_business_schema(), {
        "@context": "https://schema.org", "@type": "Person", "name": "Michael Patterson",
        "jobTitle": "Author and Founder, Candid Circle Pro LLC", "homeLocation": "Orlando, Florida",
        "url": BASE + "/about.html",
    }]
    return head(
        "About Michael Patterson | Orlando Author & Founder — CCP",
        "Michael Patterson is an Orlando author of sixteen published books and founder of Candid Circle Pro LLC. He lives on Orlando's west side with Stephanie.",
        "/about.html", root, schema) + body

def contact_page():
    root = ""
    body = f"""{header(root)}
<main>
<section>
<div class="wrap">
<p class="kicker">Contact</p>
<h1 class="page">Contact Candid Circle Pro LLC</h1>
<p>One company, two crafts — reach the right line and you reach a person.</p>
<div class="grid">
<div class="card">
<h3>Books &amp; General</h3>
<p>Publishing questions, the catalog, and everything else:<br>
<strong><a href="tel:+14075564658">{PHONE_PUBLIC}</a></strong></p>
</div>
<div class="card">
<h3>Executive Solutions — Services</h3>
<p>Turnovers, cleanouts, soft wash, grounds, and janitorial quotes:<br>
<strong><a href="tel:+14079845793">{PHONE_SERVICES}</a></strong></p>
</div>
<div class="card">
<h3>Email</h3>
<p>For either lane, any time:<br>
<strong><a href="mailto:{EMAIL}">{EMAIL}</a></strong></p>
<a class="btn dark" href="mailto:{EMAIL}?subject=Candid%20Circle%20Pro%20Inquiry">Send an Email</a>
</div>
</div>
<h2>Where We Are</h2>
<p>Candid Circle Pro LLC<br>{ADDRESS}</p>
<p>Services cover <strong>Orlando, Florida and surrounding Central Florida communities</strong>. Books ship worldwide through our retail partners.</p>
<p>Service terms: no fee, no contract, no minimum. Inquire about packing, unloading, room rearranging, storage containers, and unit cleaning.</p>
</div>
</section>
</main>
{footer(root)}"""
    return head(
        "Contact Candid Circle Pro LLC | Orlando, FL — Call or Email",
        "Contact Candid Circle Pro LLC in Orlando, FL. Books and general: (407) 556-4658. Services: (407) 984-5793. Email michaelscreationz1@gmail.com. Write today.",
        "/contact.html", root, [local_business_schema()]) + body

# -------------------------------------------------------------------- main
def write(rel, content):
    path = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    return rel

def main():
    pages = []
    pages.append(write("index.html", index_page()))
    pages.append(write("services.html", services_hub()))
    for s in SERVICES:
        pages.append(write(f"services/{s['slug']}.html", service_page(s)))
    pages.append(write("books.html", books_hub()))
    for b in BOOKS:
        pages.append(write(f"books/{b['slug']}.html", book_page(b)))
    pages.append(write("about.html", about_page()))
    pages.append(write("contact.html", contact_page()))

    with open(os.path.join(ROOT, "styles.css"), "w", encoding="utf-8") as f:
        f.write(CSS)

    urls = []
    for p in pages:
        url = BASE + "/" if p == "index.html" else BASE + "/" + p
        urls.append(url)
    sm = ['<?xml version="1.0" encoding="UTF-8"?>',
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u in urls:
        sm.append(f"<url><loc>{u}</loc></url>")
    sm.append("</urlset>")
    write("sitemap.xml", "\n".join(sm) + "\n")
    write("robots.txt", "User-agent: *\nAllow: /\n\nSitemap: " + BASE + "/sitemap.xml\n")
    print(f"Built {len(pages)} HTML pages + styles.css + sitemap.xml ({len(urls)} URLs) + robots.txt")

if __name__ == "__main__":
    main()
