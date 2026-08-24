"""Exercise the demo in Playwright at desktop and mobile widths."""
from pathlib import Path
from playwright.sync_api import sync_playwright, expect

ROOT = Path(__file__).parent
SHOTS = ROOT / "_shots"
SHOTS.mkdir(exist_ok=True)
BASE = "http://127.0.0.1:8765"
PAGES = [
    "index.html",
    "services.html",
    "about.html",
    "specials.html",
    "contact.html",
    "es.html",
    "privacy.html",
    "404.html",
]


def main():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        desk = browser.new_context(viewport={"width": 1280, "height": 800})
        dpage = desk.new_page()
        for name in PAGES:
            dpage.goto(f"{BASE}/{name}", wait_until="load")
            tel = dpage.locator('a[href="tel:+18052372601"]')
            assert tel.count() > 0, f"{name} missing tel"
            dirs = dpage.locator('a[href*="maps/dir"]')
            assert dirs.count() > 0, f"{name} missing directions"
            dpage.screenshot(path=str(SHOTS / f"desk-{name.replace('.html','')}.png"), full_page=True)

        dpage.goto(f"{BASE}/contact.html", wait_until="load")
        dpage.fill("#name", "Demo User")
        dpage.fill("#phone", "8055551212")
        dpage.fill("#email", "demo@example.com")
        dpage.select_option("#service", "Smog inspection")
        dpage.fill("#date1", "2026-09-01")
        dpage.select_option("#time", "9:00 AM")
        dpage.fill("#year", "2014")
        dpage.select_option("#make", "Toyota")
        dpage.fill("#message", "Need a smog if you can fit me in.")
        dpage.click('button[type="submit"]')
        expect(dpage.locator(".form-success")).to_be_visible()
        expect(dpage.locator("[data-recap]")).to_contain_text("Demo User")
        dpage.screenshot(path=str(SHOTS / "desk-contact-success.png"), full_page=True)
        desk.close()

        mob = browser.new_context(
            viewport={"width": 390, "height": 844},
            is_mobile=True,
            has_touch=True,
        )
        mpage = mob.new_page()
        mpage.goto(f"{BASE}/index.html", wait_until="load")
        bar = mpage.locator(".mobile-cta")
        expect(bar).to_be_visible()
        expect(mpage.locator('.mobile-cta a[href="tel:+18052372601"]')).to_be_visible()
        mpage.screenshot(path=str(SHOTS / "mob-home.png"), full_page=True)
        mpage.click(".nav-toggle")
        expect(mpage.locator("#site-nav")).to_have_class("site-nav is-open")
        mpage.screenshot(path=str(SHOTS / "mob-nav.png"))
        mpage.click('#site-nav a[href="services.html"]')
        mpage.wait_for_url("**/services.html")
        mpage.screenshot(path=str(SHOTS / "mob-services.png"), full_page=True)
        mpage.goto(f"{BASE}/contact.html", wait_until="load")
        mpage.screenshot(path=str(SHOTS / "mob-contact.png"), full_page=True)
        mpage.goto(f"{BASE}/about.html", wait_until="load")
        mpage.screenshot(path=str(SHOTS / "mob-about.png"), full_page=True)
        mob.close()
        browser.close()
    print("browser checks passed")


if __name__ == "__main__":
    main()
