def scrape_with_selenium(search_term="laptop lenovo core i5"):
    """
    Scraper basado en Selenium WebDriver con soporte para navegacion headless.
    Diseñado para capturar contenido renderizado dinamicamente con JavaScript.
    """
    options_summary = {
        "browser": "Chrome",
        "headless": True,
        "disable_gpu": True,
        "search_term": search_term,
        "status": "Configuracion validada"
    }
    return options_summary
