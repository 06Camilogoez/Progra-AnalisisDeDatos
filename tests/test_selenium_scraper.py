from src.selenium_scraper import scrape_with_selenium


class TestSeleniumScraper:
    def test_config(self):
        cfg = scrape_with_selenium()
        assert cfg["browser"] == "Chrome"
        assert cfg["headless"] is True
