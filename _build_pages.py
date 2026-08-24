"""Generate static HTML pages for the Matt's Smog and Car Care demo."""
from pathlib import Path

ROOT = Path(__file__).parent
TEL = "tel:+18052372601"
PHONE = "(805) 237-2601"
ADDR = "834 Paso Robles St"
CITY = "Paso Robles, CA 93446"
MAPS = "https://www.google.com/maps/dir/?api=1&amp;destination=834+Paso+Robles+St+Paso+Robles+CA+93446"
MAP_EMBED = "https://maps.google.com/maps?q=834%20Paso%20Robles%20St%20Paso%20Robles%20CA%2093446&amp;z=16&amp;output=embed"
FONTS = "https://fonts.googleapis.com/css2?family=Oswald:wght@500;600;700&amp;family=Outfit:wght@400;600;700;800&amp;display=swap"
THEME = "#1c1712"

NAV = [
    ("index.html", "Home"),
    ("services.html", "Services"),
    ("about.html", "About"),
    ("specials.html", "Specials"),
    ("contact.html", "Contact"),
    ("es.html", "Español"),
]

MAKES = [
    "Acura", "Audi", "BMW", "Buick", "Cadillac", "Chevrolet", "Chrysler", "Dodge",
    "Ford", "Genesis", "GMC", "Honda", "Hummer", "Hyundai", "Infiniti", "Jaguar",
    "Jeep", "Karma", "Kia", "Land Rover", "Lexus", "Lincoln", "Lotus", "Lucid",
    "Maserati", "MINI", "Mazda", "Mercedes-Benz", "Mercury", "Mitsubishi", "Nissan",
    "Polestar", "Pontiac", "Porsche", "Rivian", "Saab", "Saturn", "Scion", "Smart",
    "Subaru", "Suzuki", "Tesla", "Toyota", "Volkswagen", "Volvo", "Other",
]

SERVICE_OPTIONS = [
    "Smog inspection",
    "Check engine / diagnostics",
    "Brakes",
    "Oil change / maintenance",
    "Air conditioning",
    "Electrical",
    "Transmission / clutch",
    "Cooling system",
    "Suspension / axle",
    "Not sure — call me",
]

TIMES = [
    "First available",
    "8:00 AM", "8:30 AM", "9:00 AM", "9:30 AM", "10:00 AM", "10:30 AM",
    "11:00 AM", "11:30 AM", "12:00 PM", "12:30 PM", "1:00 PM", "1:30 PM",
    "2:00 PM", "2:30 PM", "3:00 PM", "3:30 PM", "4:00 PM", "4:30 PM", "5:00 PM",
]


def options(items):
    return "\n".join(f'                  <option>{item}</option>' for item in items)


def page(title, description, canonical, active, main, extra_head="", robots=None, image="assets/hero.jpg", lang="en"):
    nav = []
    for href, label in NAV:
        cls = ' class="is-active"' if href == active else ""
        nav.append(f'        <a href="{href}"{cls}>{label}</a>')
    nav_html = "\n".join(nav)
    robots_tag = f'\n  <meta name="robots" content="{robots}">' if robots else ""
    skip = "Saltar al contenido" if lang == "es" else "Skip to content"
    banner = (
        "Demo — no es el sitio en vivo. El formulario no envía correo al taller."
        if lang == "es"
        else "Demo rebuild — not the live shop site. Form does not email the shop."
    )
    menu = "Menú" if lang == "es" else "Menu"
    call_btn = f"Llamar {PHONE}" if lang == "es" else f"Call {PHONE}"
    dir_label = "Cómo llegar" if lang == "es" else "Directions"
    contact_label = "Contacto" if lang == "es" else "Contact"
    pages_h = "Páginas" if lang == "es" else "Pages"
    fine = (
        f'© <span data-year>2026</span> Matt’s Smog and Car Care. Demo de autorepairpasorobles.com — no es el sitio en vivo, y el formulario no envía correo. No se contactó al negocio.'
        if lang == "es"
        else f'© <span data-year>2026</span> Matt’s Smog and Car Care. Demo rebuild of autorepairpasorobles.com — not the live shop site, and the form does not email the shop. The business was not contacted.'
    )
    util_left = "Paso Robles · desde mayo 2010" if lang == "es" else "Paso Robles independent shop · since May 2010"
    util_hours = "Lun–Vie 8:00–5:30 · Sáb 8:00–3:00" if lang == "es" else "Mon–Fri 8:00am–5:30pm · Sat 8:00am–3:00pm"
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{description}">
  <link rel="canonical" href="{canonical}">{robots_tag}
  <meta name="theme-color" content="{THEME}">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{description}">
  <meta property="og:type" content="website">
  <meta property="og:url" content="{canonical}">
  <meta property="og:image" content="{image}">
  <link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="{FONTS}" rel="stylesheet">
  <link rel="stylesheet" href="css/styles.css">{extra_head}
</head>
<body>
  <a class="skip-link" href="#main">{skip}</a>
  <div class="demo-banner">{banner}</div>
  <div class="util-bar">
    <div class="wrap">
      <span>{util_left}</span>
      <span>{util_hours}</span>
      <a href="{TEL}">{PHONE}</a>
    </div>
  </div>
  <header class="site-header">
    <div class="wrap header-inner">
      <a class="logo" href="index.html">
        <img src="assets/logo.svg" alt="">
        <span class="logo-text">
          <strong>Matt’s Smog</strong>
          <span>Car Care · Paso Robles</span>
        </span>
      </a>
      <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="site-nav">{menu}</button>
      <nav id="site-nav" class="site-nav" aria-label="Primary">
{nav_html}
      </nav>
      <a class="btn btn-call" href="{TEL}">{call_btn}</a>
    </div>
  </header>
  <main id="main">
{main}
  </main>
  <footer class="site-footer">
    <div class="wrap footer-grid">
      <div>
        <h3>Matt’s Smog and Car Care</h3>
        <p>Independent shop in Paso Robles since May 2010</p>
        <p><a href="{TEL}">{PHONE}</a><br>
          {ADDR}<br>{CITY}</p>
      </div>
      <div>
        <h3>{pages_h}</h3>
        <ul>
          <li><a href="index.html">Home</a></li>
          <li><a href="services.html">Services</a></li>
          <li><a href="about.html">About</a></li>
          <li><a href="specials.html">Specials</a></li>
          <li><a href="contact.html">Contact</a></li>
          <li><a href="es.html">Español</a></li>
          <li><a href="privacy.html">Privacy</a></li>
        </ul>
      </div>
      <div>
        <h3>Call / map</h3>
        <ul>
          <li><a href="{TEL}">Tap to call</a></li>
          <li><a href="{MAPS}" target="_blank" rel="noopener">{dir_label}</a></li>
          <li><a href="contact.html#hours">Hours</a></li>
          <li><a href="contact.html">{contact_label}</a></li>
        </ul>
      </div>
    </div>
    <div class="wrap fine">
      <p>{fine}</p>
    </div>
  </footer>
  <nav class="mobile-cta" aria-label="Phone actions">
    <a href="{TEL}">Call</a>
    <a class="secondary" href="{MAPS}" target="_blank" rel="noopener">Directions</a>
    <a class="secondary" href="contact.html">Contact</a>
  </nav>
  <script src="js/main.js"></script>
</body>
</html>
"""


SCHEMA = """
  <script type="application/ld+json">
  {
    "@context": "https://schema.org",
    "@type": "AutoRepair",
    "name": "Matt's Smog and Car Care",
    "alternateName": "Matt's Smog & Car Care",
    "description": "Independent smog inspection and auto repair shop in Paso Robles, California, open since May 2010.",
    "url": "https://www.autorepairpasorobles.com/",
    "telephone": "+18052372601",
    "image": "assets/hero.jpg",
    "foundingDate": "2010-05",
    "address": {
      "@type": "PostalAddress",
      "streetAddress": "834 Paso Robles St",
      "addressLocality": "Paso Robles",
      "addressRegion": "CA",
      "postalCode": "93446",
      "addressCountry": "US"
    },
    "openingHoursSpecification": [
      {
        "@type": "OpeningHoursSpecification",
        "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"],
        "opens": "08:00",
        "closes": "17:30"
      },
      {
        "@type": "OpeningHoursSpecification",
        "dayOfWeek": "Saturday",
        "opens": "08:00",
        "closes": "15:00"
      }
    ],
    "areaServed": "Paso Robles"
  }
  </script>"""


HOME = f"""    <section class="hero">
      <img class="hero-bg" src="assets/hero.jpg" alt="Independent two-bay shop against oak-dotted Central Coast hills at golden hour">
      <div class="hero-overlay"></div>
      <div class="wrap hero-copy">
        <p class="kicker">{ADDR} · {CITY}</p>
        <h1>Smog and car care. Tap to call.</h1>
        <p>Matt’s Smog and Car Care — independent shop in Paso Robles since May 2010. Last-minute smog if they can fit you in. Phone is the conversion: <a href="{TEL}">{PHONE}</a>.</p>
        <div class="hero-actions">
          <a class="btn btn-primary" href="{TEL}">Call {PHONE}</a>
          <a class="btn btn-ghost" href="{MAPS}" target="_blank" rel="noopener">Directions</a>
          <a class="btn btn-ghost" href="contact.html">Request a time</a>
        </div>
      </div>
    </section>

    <div class="wrap">
      <ul class="chips" aria-label="Quick facts">
        <li><strong>May 2010</strong><span>open</span></li>
        <li><strong>Smog</strong><span>+ repair</span></li>
        <li><strong>Mon–Sat</strong><span>see hours</span></li>
        <li><strong><a href="{TEL}">{PHONE}</a></strong><span>tap to call</span></li>
      </ul>
    </div>

    <section class="section">
      <div class="wrap split">
        <div>
          <p class="eyebrow">The shop</p>
          <h2>Independent Paso Robles repair, not a chain brochure</h2>
          <p>The live Autovation site still prints the phone as plain text and a broken “Contact form not found.” This demo leads with tap-to-call and a working request form.</p>
          <p>Since May 2010, people have been bringing auto repair in Paso Robles here. The shop says technicians take time to listen, charge a fair price, and only do the work the car needs. If you need a last-minute smog inspection, they will do their best to work you into the schedule.</p>
          <p>Live tagline: professional service at hometown prices. Live services range from air conditioning, routine maintenance, and smog inspections to brake work and computer diagnostics.</p>
          <div class="badge-row">
            <span class="badge">Smog</span>
            <span class="badge">Diagnostics</span>
            <span class="badge">Brakes</span>
            <span class="badge">Maintenance</span>
            <span class="badge">A/C</span>
            <span class="badge">Electrical</span>
          </div>
          <div class="cta-row">
            <a class="btn btn-primary" href="{TEL}">Tap to call</a>
            <a class="btn btn-outline" href="about.html">About the shop</a>
          </div>
        </div>
        <img src="assets/shop.jpg" alt="Independent shop bay with a car on the lift and afternoon light through the door">
      </div>
    </section>

    <section class="section alt">
      <div class="wrap">
        <div class="section-head">
          <p class="eyebrow">Services</p>
          <h2>What the live pages list</h2>
          <p>Homepage boxes plus the Services list and About copy. No prices invented here — the live coupon page is from 2013. Call for today’s smog price.</p>
        </div>
        <div class="svc-list">
          <a class="svc" href="services.html#smog">
            <img src="assets/smog.jpg" alt="">
            <div>
              <h3>Smog inspections</h3>
              <p>Named in the shop title and About. Last-minute smog if they can squeeze you in.</p>
            </div>
            <span class="go">Details</span>
          </a>
          <a class="svc" href="services.html#diagnostics">
            <img src="assets/diagnostics.jpg" alt="">
            <div>
              <h3>Complete diagnostic &amp; repairs</h3>
              <p>Check engine light on? Hearing a funny noise? Live copy: mechanics are sharp, prices are fair.</p>
            </div>
            <span class="go">Details</span>
          </a>
          <a class="svc" href="services.html#maintenance">
            <img src="assets/oil.jpg" alt="">
            <div>
              <h3>Preventive maintenance</h3>
              <p>Live copy: properly maintain the vehicle and avoid costly repairs.</p>
            </div>
            <span class="go">Details</span>
          </a>
          <a class="svc" href="services.html#brakes">
            <img src="assets/brakes.jpg" alt="">
            <div>
              <h3>Brake service</h3>
              <p>Disc and drum work. Live copy: see them first; they fix brake problems quickly and affordably.</p>
            </div>
            <span class="go">Details</span>
          </a>
          <a class="svc" href="services.html#ac">
            <img src="assets/ac.jpg" alt="">
            <div>
              <h3>Air conditioning</h3>
              <p>Listed on Home, About, and Services. Call for A/C repair.</p>
            </div>
            <span class="go">Details</span>
          </a>
        </div>
        <div class="cta-row">
          <a class="btn btn-outline" href="services.html">Full service list</a>
          <a class="btn btn-primary" href="{TEL}">Call {PHONE}</a>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="wrap split">
        <div>
          <p class="eyebrow">As posted on the shop site</p>
          <h2>Reviews they already published</h2>
          <p>Quoted from the live Reviews page. No star rating claimed here — the homepage still says “4.8” next to a four-year-anniversary line from about 2014.</p>
          <ul class="quotes">
            <li class="quote">
              <p>“Great service! I showed up without an appointment for smog. Even with their very full day, they squeezed me in. Very quick, reasonably priced and extremely friendly.”</p>
              <cite>Jennifer I. / Paso Robles, CA — shop Reviews page</cite>
            </li>
            <li class="quote">
              <p>“AND they do more than just SMOGS! Matt changes my oil, rotates my tires, and check’s out and fixes those annoying noises older cars make!”</p>
              <cite>Stacia F. / Paso Robles, CA — Yelp, posted on the shop site</cite>
            </li>
            <li class="quote">
              <p>“These are the only guys in the area that knew the new rules about Diesel trucks and programmers/chips… Friendly service, good prices, I’d go back.”</p>
              <cite>Dougie F. / Atascadero, CA — Yelp, posted on the shop site</cite>
            </li>
          </ul>
        </div>
        <div>
          <p class="eyebrow">Hours</p>
          <h2>From the live homepage table</h2>
          <ul class="hours-rows" aria-label="Hours">
            <li><span>Monday</span><strong>8:00 AM – 5:30 PM</strong></li>
            <li><span>Tuesday</span><strong>8:00 AM – 5:30 PM</strong></li>
            <li><span>Wednesday</span><strong>8:00 AM – 5:30 PM</strong></li>
            <li><span>Thursday</span><strong>8:00 AM – 5:30 PM</strong></li>
            <li><span>Friday</span><strong>8:00 AM – 5:30 PM</strong></li>
            <li><span>Saturday</span><strong>8:00 AM – 3:00 PM</strong></li>
            <li><span>Sunday</span><strong>Closed</strong></li>
          </ul>
          <p class="note">Hours as printed on autorepairpasorobles.com. Call to confirm before you drive over.</p>
          <div class="cta-row">
            <a class="btn btn-primary" href="{TEL}">Call {PHONE}</a>
            <a class="btn btn-outline" href="{MAPS}" target="_blank" rel="noopener">Directions</a>
          </div>
        </div>
      </div>
    </section>

    <section class="band">
      <div class="wrap">
        <p class="eyebrow">Paso Robles</p>
        <h2>Need the car today? Call first.</h2>
        <p>Live copy: they go out of their way to help, and they know time is of the essence. Tap to call <a href="{TEL}">{PHONE}</a> · {ADDR}, {CITY}.</p>
        <div class="cta-row">
          <a class="btn btn-primary" href="{TEL}">Call {PHONE}</a>
          <a class="btn btn-ghost" href="contact.html">Request a time</a>
        </div>
      </div>
    </section>"""


SERVICES = f"""    <section class="page-hero">
      <img src="assets/smog.jpg" alt="Exhaust probe during a smog inspection in a small shop">
      <div class="scrim"></div>
      <div class="wrap">
        <p class="kicker">Paso Robles auto repair</p>
        <h1>Smog, diagnostics, brakes, A/C, maintenance</h1>
        <p><a href="{TEL}">{PHONE}</a> · {ADDR}</p>
      </div>
    </section>

    <section class="section">
      <div class="wrap">
        <article class="service-block" id="smog">
          <img src="assets/smog.jpg" alt="">
          <div>
            <p class="eyebrow">Emissions</p>
            <h2>Smog inspections</h2>
            <p>The shop is named for it. About and Home both say they handle smog inspections and will try to work in a last-minute test. A shop-posted review mentions diesel / CARB programmer rules. Call for current certificate pricing — the live Specials page still shows a 2013 coupon.</p>
            <a class="btn btn-primary" href="{TEL}">Call {PHONE}</a>
          </div>
        </article>
        <article class="service-block" id="diagnostics">
          <img src="assets/diagnostics.jpg" alt="">
          <div>
            <p class="eyebrow">Find the problem</p>
            <h2>Engine diagnostics &amp; check-engine light</h2>
            <p>Live Services list: Engine Diagnostics &amp; Troubleshooting; Check Engine Light Code Diagnosis. Homepage: “Check engine light on? Hearing a funny noise? Bring it to us.”</p>
            <a class="btn btn-primary" href="{TEL}">Call {PHONE}</a>
          </div>
        </article>
        <article class="service-block" id="brakes">
          <img src="assets/brakes.jpg" alt="">
          <div>
            <p class="eyebrow">Stopping</p>
            <h2>Brake service</h2>
            <p>Live Services: Disc Brake and Drum Brake Service; ABS Service &amp; Electronic Brake Repair; Traction Control System Repairs. Homepage: brake repairs don’t have to be expensive if you go to the right shop.</p>
            <a class="btn btn-primary" href="{TEL}">Call {PHONE}</a>
          </div>
        </article>
        <article class="service-block" id="maintenance">
          <img src="assets/oil.jpg" alt="">
          <div>
            <p class="eyebrow">Upkeep</p>
            <h2>Tune-ups, oil changes, scheduled maintenance</h2>
            <p>Live Services: Tune-ups and Oil Changes; Preventive or Scheduled Maintenance Services. A shop-posted review mentions oil changes and tire rotations.</p>
            <a class="btn btn-primary" href="{TEL}">Call {PHONE}</a>
          </div>
        </article>
        <article class="service-block" id="ac">
          <img src="assets/ac.jpg" alt="">
          <div>
            <p class="eyebrow">Climate</p>
            <h2>Air conditioning</h2>
            <p>Live Services: Air Conditioning and Auto A/C Repair. Also named on Home and About.</p>
            <a class="btn btn-primary" href="{TEL}">Call {PHONE}</a>
          </div>
        </article>
        <article class="service-block" id="more">
          <img src="assets/shop.jpg" alt="">
          <div>
            <p class="eyebrow">The rest of the live list</p>
            <h2>Electrical, drivetrain, cooling, transmission</h2>
            <p>Copied from the live Services page. No extra services added.</p>
            <ul class="checklist">
              <li>Electrical System Analysis &amp; Repair</li>
              <li>Suspension Component Replacement</li>
              <li>CV Joint Replacement</li>
              <li>Axle &amp; Drivetrain Service</li>
              <li>Automatic Transmission Service</li>
              <li>Clutch Replacement and Service</li>
              <li>Cooling System Service &amp; Repair</li>
            </ul>
            <a class="btn btn-primary" href="{TEL}">Call {PHONE}</a>
          </div>
        </article>
      </div>
    </section>

    <section class="section alt">
      <div class="wrap">
        <p class="eyebrow">Makes</p>
        <h2>The live schedule form lists these</h2>
        <p>Vehicle makes from the Schedule Service dropdown. Spelling “Cadilac” on the live form is Cadillac here.</p>
        <ul class="city-chips">
          {"".join(f"<li>{m}</li>" for m in MAKES if m != "Other")}
        </ul>
        <p class="note" style="margin-top:0.8rem">Call if you do not see the make. Live form also has Other.</p>
        <div class="cta-row">
          <a class="btn btn-primary" href="{TEL}">Call {PHONE}</a>
          <a class="btn btn-outline" href="contact.html">Request a time</a>
        </div>
      </div>
    </section>"""


ABOUT = f"""    <section class="page-hero">
      <img src="assets/hero.jpg" alt="Modest independent shop on oak-covered hills">
      <div class="scrim"></div>
      <div class="wrap">
        <p class="kicker">Since May 2010</p>
        <h1>Matt’s Smog and Car Care</h1>
        <p>834 Paso Robles St, Paso Robles, CA 93446 · <a href="{TEL}">{PHONE}</a></p>
      </div>
    </section>

    <section class="section">
      <div class="wrap split">
        <div class="prose">
          <p class="eyebrow">About</p>
          <h2>Local shop. Listen first. Fair price.</h2>
          <p>Since May 2010, people have been entrusting auto repair in Paso Robles to Matt’s Smog and Car Care. The live About page still says “during the last four years” — that copy is from the Autovation brochure, not a current anniversary.</p>
          <p>The shop says its team is local residents, well trained and experienced in automotive repair. They believe in treating customers with honesty and respect, charging a fair price, and only billing for the services and parts the vehicle truly needs.</p>
          <p>Technicians take the time to listen. They say they get the job done right the first time, and that after a couple of visits, clients and technicians have become friends.</p>
          <p>If you need a last-minute smog inspection, they will do their best to work you into the schedule. They offer a warranty on labor and say they use quality parts. If a vehicle is left overnight, they keep it in a secure location indoors. Waiting area: free Wi-Fi and free coffee, per the live About page.</p>
          <p>No staff roster, email, or certifications are printed on the live site, so none are invented here. Call <a href="{TEL}">{PHONE}</a>.</p>
          <div class="cta-row">
            <a class="btn btn-primary" href="{TEL}">Call {PHONE}</a>
            <a class="btn btn-outline" href="contact.html">Map &amp; hours</a>
          </div>
        </div>
        <div>
          <p class="eyebrow">From About / Español</p>
          <ul class="hours-rows">
            <li><span>Opened</span><strong>May 2010</strong></li>
            <li><span>Phone</span><strong><a href="{TEL}">{PHONE}</a></strong></li>
            <li><span>Address</span><strong>{ADDR}<br>{CITY}</strong></li>
            <li><span>Wait</span><strong>Free Wi-Fi &amp; coffee</strong></li>
            <li><span>Overnight</span><strong>Indoor, secure</strong></li>
            <li><span>Labor</span><strong>Warranty offered</strong></li>
            <li><span>Cards</span><strong>Live homepage shows card logos</strong></li>
          </ul>
          <p class="note">Warranty terms are not spelled out on the live site. Ask when you call.</p>
        </div>
      </div>
    </section>

    <section class="section alt">
      <div class="wrap">
        <p class="eyebrow">Reviews page</p>
        <h2>Words the shop already posted</h2>
        <ul class="quotes">
          <li class="quote">
            <p>“Excellent service that didnt yank my chain! came in with a problem and matt told me how to fix it, came back 15 minutes later, and bam problem solved and still only paid lowest price! will be back again for sure!”</p>
            <cite>Stefan S. / Bradley, CA — Yelp, posted on the shop site</cite>
          </li>
          <li class="quote">
            <p>“just went to Matt’s smog care to get my smog check, the guys are great got me in right away went inspecting my car they noticed that my headlamp was out. They had one in stock were able to get it in there and had me back on the road in less than an hour.”</p>
            <cite>Paul S. / Atascadero, CA — Yelp, posted on the shop site</cite>
          </li>
          <li class="quote">
            <p>“Great honest service!! Easy to trust. Matt and his crew are super friendly.”</p>
            <cite>Stacia F. / Paso Robles, CA — Yelp, posted on the shop site</cite>
          </li>
        </ul>
      </div>
    </section>"""


CONTACT = f"""    <section class="page-hero">
      <img src="assets/shop.jpg" alt="Shop bay looking out the open door">
      <div class="scrim"></div>
      <div class="wrap">
        <p class="kicker">Call, map, or write</p>
        <h1>Tap to call. Then come by Paso Robles St.</h1>
        <p><a href="{TEL}">{PHONE}</a> · {ADDR}, {CITY}</p>
      </div>
    </section>

    <section class="section">
      <div class="wrap split">
        <div id="hours">
          <p class="eyebrow">Shop</p>
          <h2>Matt’s Smog and Car Care</h2>
          <ul class="nap">
            <li><span>Phone</span><strong><a href="{TEL}">{PHONE}</a></strong></li>
            <li><span>Address</span><strong>{ADDR}<br>{CITY}</strong></li>
            <li><span>Hours</span><strong>Mon–Fri 8:00 a.m.–5:30 p.m.<br>Sat 8:00 a.m.–3:00 p.m.<br>Sun closed</strong></li>
            <li><span>Email</span><strong>Not listed on the live site</strong></li>
          </ul>
          <ul class="hours-rows" aria-label="Hours">
            <li><span>Monday</span><strong>8:00 AM – 5:30 PM</strong></li>
            <li><span>Tuesday</span><strong>8:00 AM – 5:30 PM</strong></li>
            <li><span>Wednesday</span><strong>8:00 AM – 5:30 PM</strong></li>
            <li><span>Thursday</span><strong>8:00 AM – 5:30 PM</strong></li>
            <li><span>Friday</span><strong>8:00 AM – 5:30 PM</strong></li>
            <li><span>Saturday</span><strong>8:00 AM – 3:00 PM</strong></li>
            <li><span>Sunday</span><strong>Closed</strong></li>
          </ul>
          <div class="cta-row">
            <a class="btn btn-primary" href="{TEL}">Call {PHONE}</a>
            <a class="btn btn-outline" href="{MAPS}" target="_blank" rel="noopener">Directions</a>
          </div>
          <p class="note">The live Contact page form is missing. Live Directions page is a broken Google Map shortcode. Hours are from the homepage table. No email is published. Call to confirm Saturday and holiday hours.</p>
          <div class="map-wrap">
            <a class="map-fallback" href="{MAPS}" target="_blank" rel="noopener">Open in Google Maps — {ADDR}</a>
            <iframe title="Map of Matt’s Smog and Car Care in Paso Robles" referrerpolicy="no-referrer-when-downgrade" src="{MAP_EMBED}"></iframe>
          </div>
        </div>
        <div>
          <h2>Request a time</h2>
          <p class="note">Fields follow the live Schedule Service page (name, phone, email, two dates, time, year, make, comments). Selected times are not confirmed appointments — live copy says a staff member will call back. This demo stores the request in your browser only. Call the shop to finish.</p>
          <div class="form-success" hidden>
            <p><strong>Got it, <span data-thanks-name>there</span>.</strong> Nothing was emailed. Call <a href="{TEL}">{PHONE}</a> to actually book it.</p>
            <pre data-recap></pre>
          </div>
          <form class="lead-form" data-form="visit" novalidate>
            <div class="field hp" aria-hidden="true">
              <label for="website">Website</label>
              <input id="website" name="website" type="text" tabindex="-1" autocomplete="off">
            </div>
            <div class="field">
              <label for="name">Name</label>
              <input id="name" name="name" type="text" autocomplete="name" required>
              <div class="field-error"></div>
            </div>
            <div class="field">
              <label for="phone">Phone</label>
              <input id="phone" name="phone" type="tel" autocomplete="tel" inputmode="tel" required>
              <div class="field-error"></div>
            </div>
            <div class="field">
              <label for="email">Email</label>
              <input id="email" name="email" type="email" autocomplete="email" required>
              <div class="field-error"></div>
            </div>
            <div class="field">
              <label for="service">Service</label>
              <select id="service" name="service" required>
                <option value="">Choose one</option>
{options(SERVICE_OPTIONS)}
              </select>
              <div class="field-error"></div>
            </div>
            <div class="form-row">
              <div class="field">
                <label for="date1">First choice date</label>
                <input id="date1" name="date1" type="date" required>
                <div class="field-error"></div>
              </div>
              <div class="field">
                <label for="date2">Alternative date</label>
                <input id="date2" name="date2" type="date">
                <div class="field-error"></div>
              </div>
            </div>
            <div class="field">
              <label for="time">Time</label>
              <select id="time" name="time" required>
                <option value="">Choose one</option>
{options(TIMES)}
              </select>
              <div class="field-error"></div>
            </div>
            <div class="form-row">
              <div class="field">
                <label for="year">Year</label>
                <input id="year" name="year" type="number" inputmode="numeric" min="1970" max="2027" required>
                <div class="field-error"></div>
              </div>
              <div class="field">
                <label for="make">Make</label>
                <select id="make" name="make" required>
                  <option value="">Choose one</option>
{options(MAKES)}
                </select>
                <div class="field-error"></div>
              </div>
            </div>
            <div class="field">
              <label for="message">Comments</label>
              <textarea id="message" name="message" required></textarea>
              <div class="field-error"></div>
            </div>
            <button class="btn btn-primary" type="submit">Save request on this device</button>
            <p class="note">Live schedule note: selected times are not confirmed appointments. Daily workload varies. Saturday closes at 3:00 PM per the homepage. Live time dropdown ran 7:00 AM–6:45 PM; this one stays inside posted hours.</p>
          </form>
        </div>
      </div>
    </section>"""


ES = f"""    <section class="page-hero">
      <img src="assets/hero.jpg" alt="Taller independiente frente a colinas de encino">
      <div class="scrim"></div>
      <div class="wrap">
        <p class="kicker">{ADDR} · {CITY}</p>
        <h1>Inspección de smog y reparación en Paso Robles</h1>
        <p><a href="{TEL}">{PHONE}</a></p>
      </div>
    </section>

    <section class="section">
      <div class="wrap prose">
        <p class="eyebrow">En español</p>
        <h2>Desde mayo de 2010</h2>
        <p>La página en español del sitio en vivo todavía dice “durante los últimos cuatro años.” Esa es copia antigua del tema Autovation. En inglés el taller fecha su apertura en mayo de 2010.</p>
        <p>Matt’s Smog and Car Care ha servido a clientes con inspecciones de smog, mantenimiento de rutina y diversas reparaciones. Cuando se trata de reparación de carros en Paso Robles, CA, el sitio dice que puede confiar en un trato justo y en que el trabajo se hace bien lo más rápido posible.</p>
        <p>Cada técnico cree en proveer mano de obra superior y servicio al cliente. Toman el tiempo para conocerle a usted y sus necesidades automotrices. El vehículo se repara en un edificio limpio y se maneja con cuidado. Si usted decide esperar, hay un área de espera con café y Wi-Fi gratuita. Si el vehículo se queda de noche, lo guardan en un lugar seguro en el interior. Ofrecen una garantía en mano de obra.</p>
        <p>Manejan inspecciones de smog, mantenimiento de rutina, reparación de frenos, reparación de aire acondicionado y diagnóstico del motor.</p>
        <p>Llame al <a href="{TEL}">{PHONE}</a>. No hay correo electrónico en el sitio en vivo. El formulario de contacto original está roto; use el teléfono o la página de <a href="contact.html">Contact</a>.</p>
        <div class="cta-row">
          <a class="btn btn-primary" href="{TEL}">Llamar {PHONE}</a>
          <a class="btn btn-outline" href="{MAPS}" target="_blank" rel="noopener">Cómo llegar</a>
          <a class="btn btn-outline" href="contact.html">Pedir hora</a>
        </div>
      </div>
    </section>

    <section class="section alt">
      <div class="wrap">
        <p class="eyebrow">Horario</p>
        <h2>Tabla del sitio en vivo</h2>
        <ul class="hours-rows" aria-label="Horario">
          <li><span>Lunes</span><strong>8:00 AM – 5:30 PM</strong></li>
          <li><span>Martes</span><strong>8:00 AM – 5:30 PM</strong></li>
          <li><span>Miércoles</span><strong>8:00 AM – 5:30 PM</strong></li>
          <li><span>Jueves</span><strong>8:00 AM – 5:30 PM</strong></li>
          <li><span>Viernes</span><strong>8:00 AM – 5:30 PM</strong></li>
          <li><span>Sábado</span><strong>8:00 AM – 3:00 PM</strong></li>
          <li><span>Domingo</span><strong>Cerrado</strong></li>
        </ul>
        <p class="note">Confirme por teléfono antes de ir. {ADDR}, {CITY}.</p>
      </div>
    </section>"""


NOT_FOUND = f"""    <section class="section">
    <div class="wrap prose">
      <p class="eyebrow">404</p>
      <h1>That page is not on this demo</h1>
      <p>The live WordPress/Autovation site used paths like /contact-us/, /schedule-service/, /specials/, /directions/, /reviews/, /en-espanol/, and /auto-repair-in-paso-robles-about/. This rebuild keeps Home, Services, About, Specials, Contact, and Español. Call the shop at <a href="{TEL}">{PHONE}</a>.</p>
      <div class="cta-row">
        <a class="btn btn-primary" href="index.html">Home</a>
        <a class="btn btn-outline" href="contact.html">Contact</a>
      </div>
    </div>
    </section>"""


SPECIALS = f"""    <section class="page-hero">
      <img src="assets/smog.jpg" alt="Smog inspection probe at a tailpipe">
      <div class="scrim"></div>
      <div class="wrap">
        <p class="kicker">As printed on the live site</p>
        <h1>Smog coupon — call to confirm today’s price</h1>
        <p>The live Specials and Print pages still show this offer. Sitemap lastmod is 2013. Do not assume the number is current.</p>
      </div>
    </section>

    <section class="section">
      <div class="wrap split">
        <div>
          <ul class="nap">
            <li><span>Live price</span><strong>$41.75 smog check</strong></li>
            <li><span>Certificate</span><strong>Not included · $8.25</strong></li>
            <li><span>Vehicles</span><strong>Most vehicles and trucks, 2000 or newer</strong></li>
            <li><span>Limit</span><strong>1 coupon per vehicle · not combined with other offers</strong></li>
            <li><span>Phone</span><strong><a href="{TEL}">{PHONE}</a></strong></li>
            <li><span>Address</span><strong>{ADDR}, {CITY}</strong></li>
          </ul>
          <p class="note">Copied from autorepairpasorobles.com/specials/ (page-sitemap lastmod 2013-07-13). This demo does not invent a new price. Call <a href="{TEL}">{PHONE}</a> before you drive over.</p>
          <div class="cta-row">
            <a class="btn btn-primary" href="{TEL}">Call to confirm price</a>
            <a class="btn btn-outline" href="{MAPS}" target="_blank" rel="noopener">Directions</a>
          </div>
        </div>
        <img src="assets/shop.jpg" alt="Independent shop bay with a car on a lift">
      </div>
    </section>"""


PRIVACY = f"""    <section class="section">
    <div class="wrap prose">
      <p class="eyebrow">Demo site</p>
      <h1>Privacy</h1>
      <p>This is a static demo rebuild of autorepairpasorobles.com. It is not the shop’s live website.</p>
      <h2>What this site stores</h2>
      <p>The contact form saves a copy of your request in <code>localStorage</code> on this browser only. Nothing is posted to a server, emailed, or sent to the shop.</p>
      <h2>What this site does not do</h2>
      <p>No analytics, no captcha phone-home, no third-party pixels. The Google Maps embed on the contact page is loaded from Google when you open that page.</p>
      <h2>Call the shop directly</h2>
      <p>To reach Matt’s Smog and Car Care, call <a href="{TEL}">{PHONE}</a>. The live site does not publish an email address.</p>
      <div class="cta-row">
        <a class="btn btn-primary" href="index.html">Home</a>
        <a class="btn btn-outline" href="contact.html">Contact</a>
      </div>
    </div>
    </section>"""


def write(name, html):
    (ROOT / name).write_text(html, encoding="utf-8")


def main():
    write(
        "index.html",
        page(
            "Matt’s Smog and Car Care | Auto Repair in Paso Robles, CA",
            "Independent smog and auto repair at 834 Paso Robles St, Paso Robles. Call (805) 237-2601.",
            "index.html",
            "index.html",
            HOME,
            extra_head=SCHEMA,
            image="assets/hero.jpg",
        ),
    )
    write(
        "services.html",
        page(
            "Services | Matt’s Smog and Car Care Paso Robles",
            "Smog inspections, diagnostics, brakes, A/C, and maintenance. Call (805) 237-2601.",
            "services.html",
            "services.html",
            SERVICES,
            image="assets/smog.jpg",
        ),
    )
    write(
        "about.html",
        page(
            "About | Matt’s Smog and Car Care Paso Robles",
            "Independent Paso Robles shop since May 2010 at 834 Paso Robles St. Call (805) 237-2601.",
            "about.html",
            "about.html",
            ABOUT,
            image="assets/hero.jpg",
        ),
    )
    write(
        "contact.html",
        page(
            "Contact | Matt’s Smog and Car Care Paso Robles",
            "Call (805) 237-2601, get directions to 834 Paso Robles St, or request a time.",
            "contact.html",
            "contact.html",
            CONTACT,
            image="assets/shop.jpg",
        ),
    )
    write(
        "specials.html",
        page(
            "Specials | Matt’s Smog and Car Care Paso Robles",
            "Smog check coupon as printed on the live Specials page. Call (805) 237-2601 to confirm today’s price.",
            "specials.html",
            "specials.html",
            SPECIALS,
            image="assets/smog.jpg",
        ),
    )
    write(
        "es.html",
        page(
            "Español | Matt’s Smog and Car Care Paso Robles",
            "Inspección de smog y reparación en 834 Paso Robles St. Llame al (805) 237-2601.",
            "es.html",
            "es.html",
            ES,
            image="assets/hero.jpg",
            lang="es",
        ),
    )
    write(
        "404.html",
        page(
            "Page not found | Matt’s Smog and Car Care",
            "That page is not on this demo.",
            "404.html",
            "index.html",
            NOT_FOUND,
            robots="noindex",
            image="assets/hero.jpg",
        ),
    )
    write(
        "privacy.html",
        page(
            "Privacy | Matt’s Smog and Car Care demo",
            "Privacy notes for the Matt’s Smog and Car Care demo site.",
            "privacy.html",
            "contact.html",
            PRIVACY,
            robots="noindex",
            image="assets/hero.jpg",
        ),
    )
    print("Wrote HTML pages.")


if __name__ == "__main__":
    main()
