from playwright.sync_api import sync_playwright

class BrowserBase:
    def __init__(self, headless=False):
        self.headless = headless

    def start(self):
        p = sync_playwright().start()
        browser = p.chromium.launch(headless=self.headless)
        page = browser.new_page()
        return p, browser, page

