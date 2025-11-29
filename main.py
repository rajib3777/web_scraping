from scraper.subaru_auto_scraper import SubaruAutoScraper
from scraper.utils import save_json

if __name__ == "__main__":
    scraper = SubaruAutoScraper(headless=False)
    data = scraper.scrape()
    save_json(data, "output/subaru_data.json")
