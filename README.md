# Mercado Libre Scraper - Laptops Analytics

Proyecto de recolección automatizada y análisis de datos de portátiles en **Mercado Libre Colombia**, desarrollado en el marco del curso *Programación para Análisis de Datos* de la **Institución Universitaria Digital de Antioquia (IU Digital)**.

**Autor:** Wilfran Camilo Valencia Goez  
**Repositorio:** [https://github.com/06Camilogoez/Progra-AnalisisDeDatos](https://github.com/06Camilogoez/Progra-AnalisisDeDatos)

---

## Estructura del Proyecto

```
Progra-AnalisisDeDatos/
├── .github/
│   └── workflows/
│       └── ci_cd.yml          # Pipeline de CI/CD automatizado
├── src/
│   ├── __init__.py
│   ├── bs4_scraper.py         # Extracción con BeautifulSoup4
│   ├── selenium_scraper.py    # Extracción dinámica con Selenium WebDriver
│   └── scrapy_spider.py       # Spider asincrónico con Scrapy
├── tests/
│   ├── __init__.py
│   ├── test_bs4_scraper.py    # Pruebas unitarias para BeautifulSoup
│   ├── test_selenium_scraper.py # Pruebas de configuración de Selenium
│   └── test_scrapy_spider.py  # Pruebas para Scrapy Spider
├── assets/
│   └── scraped_mercadolibre_laptops.csv # Dataset consolidado
├── requirements.txt
├── requirements-dev.txt
├── .gitignore
└── README.md
```

---

## Flujo DevOps y Pipeline de CI/CD

El repositorio implementa una estrategia de ramas **Git Flow adaptado** y un pipeline de integración continua con **GitHub Actions**:

1. **Linting:** Validación de sintaxis y buenas prácticas con `flake8`.
2. **Testing:** Ejecución de pruebas unitarias automatizadas con `pytest`.
3. **Coverage:** Medición de cobertura de código con `pytest-cov`.
4. **Deploy:** Despliegue y actualización continua del dataset CSV ante commits en la rama `main`.

---

## Instalación y Ejecución Local

1. Clonar el repositorio:
```bash
git clone https://github.com/06Camilogoez/Progra-AnalisisDeDatos.git
cd Progra-AnalisisDeDatos
```

2. Instalar dependencias:
```bash
pip install -r requirements.txt
pip install -r requirements-dev.txt
```

3. Ejecutar pruebas unitarias:
```bash
pytest tests/ -v
```

4. Ejecutar el scraper de BeautifulSoup:
```bash
python src/bs4_scraper.py
```
