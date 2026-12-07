"""Click through the app in a phone-sized browser and save screenshots to app/dist/shots/ (needs Playwright).
Fails on any JavaScript error. Usage: python3 tools/smoke.py"""
import os, sys
from playwright.sync_api import sync_playwright

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
page_url = "file://" + os.path.abspath(os.path.join(ROOT, "app", "dist", "index.html"))
shots = os.path.join(ROOT, "app", "dist", "shots")
os.makedirs(shots, exist_ok=True)
errors = []
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=os.environ.get("CHROME") or None)
    pg = b.new_page(viewport={"width": 390, "height": 844}, device_scale_factor=2)
    pg.on("pageerror", lambda e: errors.append(str(e)))
    pg.on("console", lambda m: m.type == "error" and errors.append(m.text))
    pg.goto(page_url); pg.wait_for_timeout(400)
    pg.screenshot(path=f"{shots}/01-home.png")
    nums = pg.evaluate("DATA.lessons.map(l=>l.n).sort((a,b)=>a-b)")
    n = len(nums)
    for k in nums:
        pg.goto(page_url + f"#lesson-{k}"); pg.wait_for_timeout(150)
        words = pg.locator(".wd").count()
        assert words > 0, f"lesson {k}: no words shown"
        for i in range(pg.locator(".sent .nm").count()):
            pg.locator(".sent .nm").nth(i).dispatch_event("click")
            assert pg.locator("#sheet.open").count() == 1, f"lesson {k}: note {i + 1} did not open"
            pg.evaluate("closeSheet()"); pg.wait_for_timeout(300)
        if k in (1, 7):
            pg.screenshot(path=f"{shots}/l{k:02d}-top.png")
            pg.locator(".sent .nm").first.dispatch_event("click"); pg.wait_for_timeout(400)
            pg.screenshot(path=f"{shots}/l{k:02d}-note.png"); pg.evaluate("closeSheet()"); pg.wait_for_timeout(300)
            pg.locator(".wd").nth(2).dispatch_event("click"); pg.wait_for_timeout(300)
            pg.screenshot(path=f"{shots}/l{k:02d}-word.png"); pg.evaluate("closeSheet()"); pg.wait_for_timeout(300)
            pg.evaluate("document.getElementById('s-wds').scrollIntoView()"); pg.wait_for_timeout(100)
            pg.screenshot(path=f"{shots}/l{k:02d}-words.png")
        pg.locator("#mk").click()
    pg.goto(page_url + "#review"); pg.wait_for_timeout(200)
    pg.locator("#sh").click(); pg.screenshot(path=f"{shots}/02-review.png")
    pg.goto(page_url + "#words"); pg.wait_for_timeout(200); pg.screenshot(path=f"{shots}/03-words.png")
    pg.goto(page_url + "#settings"); pg.wait_for_timeout(200); pg.screenshot(path=f"{shots}/04-settings.png")
    pg.goto(page_url + "#home"); pg.wait_for_timeout(200); pg.screenshot(path=f"{shots}/05-home-done.png")
    pg.locator('#crs [data-c="2"]').click(); pg.wait_for_timeout(200); pg.screenshot(path=f"{shots}/06-home-perf.png")
    pg.locator('#crs [data-c="1"]').click(); pg.wait_for_timeout(200)
    b.close()
print("\n".join(errors) or f"{n} lessons clicked through, no error; screenshots in app/dist/shots/")
sys.exit(1 if errors else 0)
