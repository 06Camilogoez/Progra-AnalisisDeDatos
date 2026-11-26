# Plataforma de Analisis de Datos - Portatiles Mercado Libre

Proyecto integrador del curso **Programacion para Analisis de Datos** en la **Institucion Universitaria Digital de Antioquia (IU Digital)**.  
Articula tecnicas de web scraping (BeautifulSoup, Selenium, Scrapy), control de versiones con Git/GitHub, automatizacion CI/CD con GitHub Actions y despliegue continuo de una aplicacion web / API REST en la nube.

**Estudiante:** Wilfran Camilo Valencia Goez  
**Repositorio GitHub:** [https://github.com/06Camilogoez/Progra-AnalisisDeDatos](https://github.com/06Camilogoez/Progra-AnalisisDeDatos)  
**Aplicacion Web en Produccion:** [https://progra-analisisdedatos.onrender.com](https://progra-analisisdedatos.onrender.com)  
**Version:** 2.0.0

---

## 1. Introduccion y Descripcion del Proyecto

El sistema recolecta, procesa y sirve informacion actualizada sobre precios, especificaciones tecnicas y reputacion de computadores portatiles para desarrollo y analisis de datos en Mercado Libre Colombia. Provee una interfaz web tipo dashboard y una API REST para consumo analitico.

---

## 2. Estructura del Repositorio

```
Progra-AnalisisDeDatos/
├── .github/
│   └── workflows/
│       └── ci_cd.yml               # Pipeline automatizado de CI/CD (GitHub Actions)
├── src/
│   ├── __init__.py
│   ├── app.py                      # Aplicacion web y API REST con FastAPI
│   ├── bs4_scraper.py              # Extractor con BeautifulSoup4
│   ├── selenium_scraper.py         # Extractor dinamico con Selenium WebDriver
│   └── scrapy_spider.py            # Spider asincronico con Scrapy
├── tests/
│   ├── __init__.py
│   ├── test_app.py                 # Pruebas de la API REST y dashboard web
│   ├── test_bs4_scraper.py         # Pruebas unitarias de BeautifulSoup con mocking
│   ├── test_selenium_scraper.py    # Pruebas de configuracion de Selenium
│   └── test_scrapy_spider.py       # Pruebas del spider de Scrapy
├── assets/
│   ├── scraped_mercadolibre_laptops.csv # Dataset consolidado
│   └── cloud_deployment_diagram.png     # Diagrama de arquitectura en la nube
├── requirements.txt                # Dependencias para produccion
├── requirements-dev.txt            # Dependencias para pruebas y linters
├── .gitignore                      # Reglas de exclusion de Git
└── README.md                       # Documentacion tecnica del proyecto
```

---

## 3. Instalacion y Uso Local

### Prerrequisitos
- Python 3.11 o superior
- Git

### Pasos de Instalacion
1. Clonar el repositorio:
   ```bash
   git clone https://github.com/06Camilogoez/Progra-AnalisisDeDatos.git
   cd Progra-AnalisisDeDatos
   ```
2. Crear y activar entorno virtual:
   ```bash
   python -m venv env
   source env/bin/activate  # En Windows: env\Scripts\activate
   ```
3. Instalar dependencias:
   ```bash
   pip install -r requirements.txt
   pip install -r requirements-dev.txt
   ```
4. Ejecutar la suite completa de pruebas:
   ```bash
   pytest tests/ -v
   ```
5. Iniciar la aplicacion web localmente:
   ```bash
   uvicorn src.app:app --reload --port 8000
   ```
   Abrir en el navegador: `http://localhost:8000`

---

## 4. Automatizacion con GitHub Actions (CI/CD)

El pipeline configurado en `.github/workflows/ci_cd.yml` implementa las siguientes etapas obligatorias:
1. **Linting (flake8):** Revision de calidad de codigo bajo estandar PEP8.
2. **Testing (pytest):** Ejecucion de 14 pruebas unitarias cubriendo scrapers y endpoints de la API.
3. **Coverage (pytest-cov):** Verificacion de cobertura de codigo con un umbral superior al 85%.
4. **Cloud Deploy (PaaS):** Despliegue automatico hacia Render Cloud PaaS al detectar integraciones a la rama `main`.

---

## 5. Despliegue en la Nube y Variables de Entorno

El servicio esta desplegado en **Render Cloud PaaS** como un *Web Service* en Python:
- **URL Publica:** [https://progra-analisisdedatos.onrender.com](https://progra-analisisdedatos.onrender.com)
- **Health Check Endpoint:** `https://progra-analisisdedatos.onrender.com/api/health`
- **Variables de Entorno Configuradas:**
  - `ENVIRONMENT=production`: Define el modo de ejecucion del servicio.
  - `PORT=10000`: Puerto dinamico asignado por el balanceador de carga.
  - `PYTHON_VERSION=3.11.9`: Runtime especificado para el contenedor.
  - `RENDER_DEPLOY_HOOK`: Secret configurado en GitHub Actions para disparar la reconstruccion automatica.
