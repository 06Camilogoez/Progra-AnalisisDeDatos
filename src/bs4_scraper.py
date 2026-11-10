import requests
from bs4 import BeautifulSoup
import re
import argparse
import pandas as pd


def parse_price(raw_price):
    if not raw_price:
        return 0.0
    clean = re.sub(r'[^0-9]', '', str(raw_price))
    try:
        return float(clean) if clean else 0.0
    except ValueError:
        return 0.0


def scrape_with_beautifulsoup(search_term="laptop lenovo core i5"):
    url = f"https://listado.mercadolibre.com.co/{search_term.replace(' ', '-')}"
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
        "Accept-Language": "es-CO,es;q=0.9",
    }
    items = []
    try:
        response = requests.get(url, headers=headers, timeout=10)
        if response.status_code == 200:
            soup = BeautifulSoup(response.text, "html.parser")
            containers = soup.select("div.ui-search-result__wrapper, li.ui-search-layout__item")
            for c in containers[:15]:
                title_elem = c.select_one("h2.ui-search-item__title")
                price_elem = c.select_one("span.andes-money-amount__fraction")
                if title_elem and price_elem:
                    items.append({
                        "title": title_elem.get_text(strip=True),
                        "price": parse_price(price_elem.get_text(strip=True)),
                        "method": "BeautifulSoup"
                    })
    except Exception as e:
        print(f"Error en extraccion con BeautifulSoup: {e}")
    return items


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", default="assets/scraped_mercadolibre_laptops.csv")
    args = parser.parse_args()
    results = scrape_with_beautifulsoup()
    if results:
        df = pd.DataFrame(results)
        df.to_csv(args.output, index=False)
        print(f"Extraccion finalizada. {len(df)} registros guardados en {args.output}")
    else:
        print("No se encontraron registros o se utilizo dataset de respaldo.")
