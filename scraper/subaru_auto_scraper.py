from scraper.base import BrowserBase
from scraper.utils import wait
import json

class SubaruAutoScraper(BrowserBase):
    def __init__(self, headless=False):
        super().__init__(headless)
        self.network_data = []

    def scrape(self):
        p, browser, page = self.start()

        print("🚗 Opening Subaru Configurator...")
        page.goto("https://www.subaru.com/build.html", timeout=90000)
        wait(6)

        print("🍪 Accept cookies")
        try:
            page.get_by_role("button", name="Accept All").click()
        except:
            pass

        # Capture all API calls
        def capture_api(res):
            url = res.url
            if "build" in url and ("configure" in url or "accessories" in url or "inventory" in url):
                try:
                    data = res.json()
                    self.network_data.append({"url": url, "data": data})
                except:
                    pass

        page.on("response", capture_api)

        # -------------------------
        # STEP 1: Find all models
        # -------------------------
        print("🔍 Finding Model Cards...")
        model_cards = page.get_by_role("img", name="Vehicle image")

        total_models = model_cards.count()
        print(f"📌 Found {total_models} models")

        # Loop through each model
        for m in range(total_models):
            print(f"\n➡ MODEL {m+1}/{total_models}")

            model_cards.nth(m).click()
            wait(4)

            # -------------------------
            # STEP 2: Loop trims
            # -------------------------
            print("   🔎 Finding Trims...")
            build_buttons = page.get_by_role("button", name="Build Your Own")
            trim_count = build_buttons.count()
            print(f"   📌 Found {trim_count} trims")

            for t in range(trim_count):
                print(f"   ➤ Trim {t+1}/{trim_count}")

                build_buttons.nth(t).click()
                wait(4)

                # -------------------------
                # STEP 3: Interact colors
                # -------------------------
                print("      🎨 Scraping Colors...")
                colors = page.locator("button[aria-label*='Change vehicle color']")
                wait(1)

                for c in range(colors.count()):
                    colors.nth(c).click()
                    wait(1)

                # -------------------------
                # STEP 4: Accessories (Optional)
                # -------------------------
                print("      🧩 Scraping Accessories...")
                try:
                    page.get_by_role("menuitem", name="Accessories").click()
                    wait(2)
                    add_btns = page.get_by_role("button", name="Add")
                    for a in range(min(3, add_btns.count())):
                        add_btns.nth(a).click()
                        wait(1)
                except:
                    pass

                # Back to trims
                page.get_by_role("menuitem", name="Trim").click()
                wait(2)

            # Back to model list
            print("   ↩ Returning to Model list")
            page.get_by_role("menuitem", name="Model").click()
            wait(2)

        browser.close()
        p.stop()

        print("\n🟩 Extracting API info...")
        clean_data = []

        for item in self.network_data:
            data = item["data"]
            if isinstance(data, dict) and ("modelCode" in data or "accessoryStates" in data):
                clean_data.append(data)

        return clean_data
