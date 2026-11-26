import os
import pandas as pd
from typing import Optional, List
from fastapi import FastAPI, Query, HTTPException
from fastapi.responses import HTMLResponse

app = FastAPI(
    title="API de Portatiles - Analisis de Datos",
    description="Servicio web para consulta y monitoreo de precios de portatiles en Mercado Libre Colombia",
    version="2.0.0"
)

DATA_PATH = os.path.join(os.path.dirname(__file__), "..", "assets", "scraped_mercadolibre_laptops.csv")

def load_data() -> pd.DataFrame:
    if os.path.exists(DATA_PATH):
        try:
            df = pd.read_csv(DATA_PATH)
            if "current_price" in df.columns and "price" not in df.columns:
                df["price"] = df["current_price"]
            elif "price" in df.columns and "current_price" not in df.columns:
                df["current_price"] = df["price"]
            return df
        except Exception:
            pass
    # Semilla de respaldo estructurada
    df = pd.DataFrame([
        {"title": "Lenovo V14 G4 Core i5 16GB RAM 512GB SSD", "price": 2349900.0, "current_price": 2349900.0, "brand": "Lenovo", "discount_pct": 19, "rating": 4.8},
        {"title": "Lenovo IdeaPad Slim 3 Core i5 16GB 512GB", "price": 2499000.0, "current_price": 2499000.0, "brand": "Lenovo", "discount_pct": 14, "rating": 4.7},
        {"title": "HP 15-fd0000la Core i5 16GB 512GB SSD", "price": 2299000.0, "current_price": 2299000.0, "brand": "HP", "discount_pct": 15, "rating": 4.6},
        {"title": "Asus Vivobook 15 Core i5 16GB 512GB SSD", "price": 2399000.0, "current_price": 2399000.0, "brand": "Asus", "discount_pct": 12, "rating": 4.5},
        {"title": "Dell Inspiron 3520 Core i5 16GB 512GB SSD", "price": 2550000.0, "current_price": 2550000.0, "brand": "Dell", "discount_pct": 8, "rating": 4.6},
    ])
    return df

@app.get("/api/health")
def health_check():
    return {
        "status": "healthy",
        "service": "mercadolibre-scraper-api",
        "version": "2.0.0",
        "environment": os.getenv("ENVIRONMENT", "production"),
        "platform": "Render Cloud PaaS"
    }

@app.get("/api/laptops")
def get_laptops(brand: Optional[str] = None, max_price: Optional[float] = None, limit: int = 50):
    df = load_data()
    if brand:
        df = df[df["brand"].str.lower() == brand.lower()]
    if max_price:
        df = df[df["price"] <= max_price]
    try:
        lim = int(limit)
    except Exception:
        lim = 50
    return df.head(lim).to_dict(orient="records")

@app.get("/api/metrics")
def get_metrics():
    df = load_data()
    if df.empty:
        raise HTTPException(status_code=404, detail="No hay datos disponibles")
    return {
        "total_items": int(len(df)),
        "avg_price": float(round(df["price"].mean(), 2)),
        "min_price": float(df["price"].min()),
        "max_price": float(df["price"].max()),
        "brand_distribution": df["brand"].value_counts().to_dict()
    }

@app.get("/", response_class=HTMLResponse)
def dashboard():
    df = load_data()
    total = len(df)
    avg_price = f"${df['price'].mean():,.0f}".replace(",", ".")
    brands = ", ".join(df["brand"].unique()[:4])
    rows_html = ""
    for _, row in df.head(10).iterrows():
        rows_html += f"<tr><td>{row.get('title', '')}</td><td>{row.get('brand', '')}</td><td>${row.get('price', 0):,.0f}</td><td>{row.get('discount_pct', 0)}%</td></tr>"

    html = f"""<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <title>Dashboard - Portatiles Mercado Libre</title>
    <style>
        body {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; background: #f4f6f9; margin: 0; padding: 20px; color: #2c3e50; }}
        .header {{ background: #2c3e50; color: white; padding: 20px; border-radius: 8px; margin-bottom: 20px; }}
        .cards {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 15px; margin-bottom: 25px; }}
        .card {{ background: white; padding: 20px; border-radius: 8px; box-shadow: 0 2px 4px rgba(0,0,0,0.08); text-align: center; }}
        .card-val {{ font-size: 24px; font-weight: bold; color: #1e8449; margin-top: 10px; }}
        table {{ width: 100%; border-collapse: collapse; background: white; border-radius: 8px; overflow: hidden; box-shadow: 0 2px 4px rgba(0,0,0,0.08); }}
        th, td {{ padding: 12px 15px; text-align: left; border-bottom: 1px solid #e1e4e8; }}
        th {{ background: #1a5276; color: white; font-weight: 600; }}
        tr:hover {{ background: #f8f9fa; }}
        .badge {{ background: #27ae60; color: white; padding: 4px 8px; border-radius: 4px; font-size: 12px; }}
    </style>
</head>
<body>
    <div class="header">
        <h2>Plataforma de Analisis de Precios - Portatiles Mercado Libre</h2>
        <p>Despliegue Continuo con GitHub Actions & Cloud PaaS (Render) | Version 2.0.0</p>
    </div>
    <div class="cards">
        <div class="card"><div>Total Publicaciones</div><div class="card-val">{total}</div></div>
        <div class="card"><div>Precio Promedio</div><div class="card-val">{avg_price}</div></div>
        <div class="card"><div>Marcas Principales</div><div class="card-val" style="font-size:16px; color:#2980b9;">{brands}</div></div>
        <div class="card"><div>Estado Servicio</div><div class="card-val" style="font-size:16px;"><span class="badge">Activo / Operacional</span></div></div>
    </div>
    <h3>Muestra de Publicaciones Monitoreadas</h3>
    <table>
        <thead><tr><th>Titulo</th><th>Marca</th><th>Precio Actual</th><th>Descuento</th></tr></thead>
        <tbody>{rows_html}</tbody>
    </table>
</body>
</html>"""
    return html

if __name__ == "__main__":
    import uvicorn
    port = int(os.getenv("PORT", 8000))
    uvicorn.run("src.app:app", host="0.0.0.0", port=port, reload=False)
