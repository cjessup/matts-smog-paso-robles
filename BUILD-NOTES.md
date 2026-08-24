# Build notes - Matt's Smog and Car Care (Paso Robles) demo

- **Pages:** https://cjessup.github.io/matts-smog-paso-robles/
- **Repo:** https://github.com/cjessup/matts-smog-paso-robles
- **Folder:** D:\GrokBot-SiteBuilder\matts-smog-paso-robles
- **Grok CLI (exact):** `C:\Users\curti\.grok\bin\grok.exe --cwd "D:\GrokBot-SiteBuilder\matts-smog-paso-robles" -m grok-4.6 --reasoning-effort high --always-approve --output-format plain --no-alt-screen --no-plan --max-turns 80 --prompt-file "D:\GrokBot-SiteBuilder\_wsr-45-prompt.md"`
- **Pages check:** HTTP 200 at 11:47 AM PT on 2026-08-24 (`status: built`, source `main` `/`)

Static HTML/CSS/JS rebuild. Autovation-Template-Blue / WordPress was not migrated.

Live original: https://www.autorepairpasorobles.com/

The business was not contacted.

## Facts used (confirmed on the live site)

- Name: Matt’s Smog and Car Care
- Address: 834 Paso Robles St, Paso Robles, CA 93446
- Phone: (805) 237-2601 — live pages print this as plain text; this demo uses `tel:+18052372601`
- Opened: May 2010 (homepage)
- Hours (homepage table): Mon–Fri 8:00AM–5:30PM, Sat 8:00AM–3:00PM, Sun Closed
- Services from Home + /services/: smog inspections, complete diagnostic & repairs / check engine, preventive maintenance, brake service (disc/drum, ABS, traction control), A/C, electrical, tune-ups and oil changes, suspension, CV joints, axle & drivetrain, automatic transmission, clutch, cooling
- About: fair treatment, clean facility, waiting area with free Wi-Fi and coffee, labor warranty, overnight indoor storage
- Specials/Print: $41.75 smog check for most vehicles and trucks, + $8.25 certificate, model year 2000 or newer, 1 coupon per vehicle, cannot combine. Lastmod 2013. Presented with “call to confirm”
- Reviews page: five printed quotes (Stefan S., Jennifer I., Paul S., Stacia F., Dougie F.)
- Español page exists
- Credit cards accepted (card-brand strip on home)
- Live schedule form note: selected times are not confirmed

## Facts omitted / not invented

- Email (not on the live site)
- ASE / NAPA / staff last names
- Current star ratings (homepage 4.8 is tied to “four-year anniversary” copy)
- Prices other than the printed smog coupon, and that coupon is not treated as current
- Amenities beyond the live About page
- Scraped Autovation photos (original SVG + generated shop visuals)

## Issues fixed

| Live Autovation brochure | This demo |
| --- | --- |
| Phone is plain text; **zero** `tel:` links | Every number is `tel:+18052372601` |
| Viewport `width=device-width` only; nav `996px !important`; desktop.css | `width=device-width, initial-scale=1`, pinch-zoom allowed, fluid layout |
| Contact form: “Error: Contact form not found.” Schedule form exists but ranking called out no booking | Working demo form (localStorage only) + sticky Call / Directions / Contact bar |
| Directions page is a broken `[google-map-v3]` shortcode | Google Maps embed + `maps/dir` links |
| Favicon points at medinaautoservice.com; Autovation chrome | Original SVG mark, independent shop look |
| Stale 4.8 / four-year copy, 2013 coupon, Google+ | Honest notes; coupon labeled call-to-confirm |

