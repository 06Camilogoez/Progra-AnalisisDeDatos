import scrapy


class LaptopSpider(scrapy.Spider):
    name = "laptop_spider"
    allowed_domains = ["mercadolibre.com.co"]
    start_urls = ["https://listado.mercadolibre.com.co/laptop-lenovo"]

    custom_settings = {
        "ROBOTSTXT_OBEY": True,
        "CONCURRENT_REQUESTS": 2,
        "DOWNLOAD_DELAY": 1.5,
    }

    def parse(self, response):
        containers = response.css("div.ui-search-result__wrapper")
        for c in containers:
            title = c.css("h2.ui-search-item__title::text").get()
            price = c.css("span.andes-money-amount__fraction::text").get()
            if title and price:
                yield {
                    "title": title.strip(),
                    "price": price.strip(),
                }
