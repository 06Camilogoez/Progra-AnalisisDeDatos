from scrapy.http import HtmlResponse
from src.scrapy_spider import LaptopSpider


class TestLaptopSpider:
    def test_spider_name(self):
        spider = LaptopSpider()
        assert spider.name == "laptop_spider"

    def test_parse_devuelve_items(self):
        spider = LaptopSpider()
        html_body = (
            b'<html><body>'
            b'<div class="ui-search-result__wrapper">'
            b'<h2 class="ui-search-item__title">Lenovo V14 G4 16GB</h2>'
            b'<span class="andes-money-amount__fraction">2650000</span>'
            b'</div>'
            b'</body></html>'
        )
        url = "https://listado.mercadolibre.com.co/laptop-lenovo"
        response = HtmlResponse(url=url, body=html_body)
        items = list(spider.parse(response))
        assert len(items) == 1
        assert items[0]["title"] == "Lenovo V14 G4 16GB"
