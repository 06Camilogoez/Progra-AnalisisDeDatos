import pytest
from unittest.mock import patch, MagicMock
from src.bs4_scraper import scrape_with_beautifulsoup, parse_price


class TestParsePrice:
    def test_precio_con_puntos(self):
        assert parse_price("$ 2.499.000") == 2499000.0

    def test_precio_sin_simbolo(self):
        assert parse_price("1850000") == 1850000.0

    def test_precio_invalido(self):
        assert parse_price("N/A") == 0.0

    def test_precio_vacio(self):
        assert parse_price("") == 0.0


class TestScrapeWithBeautifulSoup:
    @patch("src.bs4_scraper.requests.get")
    def test_retorna_lista(self, mock_get):
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.text = (
            '<div class="ui-search-result__wrapper">'
            '<h2 class="ui-search-item__title">Lenovo IdeaPad Slim 3 16GB SSD 512GB</h2>'
            '<span class="andes-money-amount__fraction">2.499.000</span>'
            '</div>'
        )
        mock_get.return_value = mock_response
        resultados = scrape_with_beautifulsoup("laptop lenovo core i5")
        assert isinstance(resultados, list)

    @patch("src.bs4_scraper.requests.get")
    def test_manejo_error_http(self, mock_get):
        mock_get.side_effect = Exception("Connection refused")
        resultados = scrape_with_beautifulsoup("laptop")
        assert resultados == []
