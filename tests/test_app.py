import pytest
from src.app import app, health_check, dashboard, get_laptops, get_metrics

def test_health_check_status_code():
    data = health_check()
    assert isinstance(data, dict)
    assert data["status"] == "healthy"
    assert data["version"] == "2.0.0"
    assert "environment" in data
    assert "platform" in data

def test_dashboard_html_response():
    html = dashboard()
    assert isinstance(html, str)
    assert "<!DOCTYPE html>" in html
    assert "Plataforma de Analisis de Precios" in html
    assert "Mercado Libre" in html

def test_get_laptops_endpoint():
    items = get_laptops()
    assert isinstance(items, list)
    assert len(items) > 0
    assert "title" in items[0]
    assert "price" in items[0]

def test_get_laptops_filter_brand():
    items = get_laptops(brand="Lenovo")
    assert isinstance(items, list)
    assert len(items) > 0
    for item in items:
        assert item["brand"].lower() == "lenovo"

def test_get_metrics_endpoint():
    metrics = get_metrics()
    assert isinstance(metrics, dict)
    assert "total_items" in metrics
    assert "avg_price" in metrics
    assert "brand_distribution" in metrics
    assert metrics["total_items"] > 0
