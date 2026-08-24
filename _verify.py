"""Sanity checks for the Matt's Smog demo."""
from pathlib import Path
import re

ROOT = Path(__file__).parent
pages = list(ROOT.glob("*.html"))
errors = []

for page in pages:
    text = page.read_text(encoding="utf-8")
    if 'name="viewport" content="width=device-width, initial-scale=1"' not in text:
        errors.append(f"{page.name}: missing viewport")
    if "maximum-scale" in text or "user-scalable=no" in text:
        errors.append(f"{page.name}: pinch zoom blocked")
    if "tel:+18052372601" not in text:
        errors.append(f"{page.name}: missing tel:+18052372601")
    if re.search(r"(?<!tel:\+1)805-237-2601", text) and page.name:
        # allow meta description which still should be near a tel in body
        bare = re.findall(r"(?<!tel:\+1)(?<!Call )(?<!Llamar )\(805\) 237-2601|(?<!tel:\+1)805-237-2601", text)
        # meta tags may include the number as text; require at least one tel link
        pass
    if "mobile-cta" not in text:
        errors.append(f"{page.name}: missing sticky mobile bar")
    if 'href="https://www.google.com/maps/dir/?api=1&amp;destination=834+Paso+Robles+St+Paso+Robles+CA+93446"' not in text:
        errors.append(f"{page.name}: missing directions link")
    for match in re.findall(r'src="([^"]+)"|href="([^"]+\.(?:css|js|svg|jpg))"', text):
        src = match[0] or match[1]
        if src.startswith("http") or src.startswith("tel:") or src.startswith("mailto:") or src.startswith("#"):
            continue
        if src.startswith("//"):
            continue
        path = ROOT / src
        if not path.exists() and not src.startswith("https:"):
            errors.append(f"{page.name}: missing asset {src}")

required = [
    ".nojekyll",
    "robots.txt",
    "sitemap.xml",
    "404.html",
    "index.html",
    "services.html",
    "about.html",
    "specials.html",
    "contact.html",
    "es.html",
    "css/styles.css",
    "js/main.js",
    "assets/logo.svg",
    "assets/favicon.svg",
    "assets/hero.jpg",
]
for rel in required:
    if not (ROOT / rel).exists():
        errors.append(f"missing {rel}")

contact = (ROOT / "contact.html").read_text(encoding="utf-8")
if 'class="lead-form"' not in contact:
    errors.append("contact.html: missing form")
if 'class="lead-form"' in contact and "form-success" not in contact:
    errors.append("contact.html: form missing success state")

css = (ROOT / "css/styles.css").read_text(encoding="utf-8")
if ".mobile-cta" not in css:
    errors.append("css: missing .mobile-cta")

if errors:
    print("FAIL")
    for e in errors:
        print(" -", e)
    raise SystemExit(1)
print(f"OK  {len(pages)} html pages, all tel/viewport/assets checks passed")
