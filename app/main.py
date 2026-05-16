from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pathlib import Path

from app.database import init_db
from app.routers import affiliates, content, products, analytics, dashboard

app = FastAPI(
    title="Passive Income Automation Toolkit",
    description="A platform for managing and automating multiple passive income streams",
    version="1.0.0",
)

BASE_DIR = Path(__file__).resolve().parent
app.mount("/static", StaticFiles(directory=str(BASE_DIR / "static")), name="static")
templates = Jinja2Templates(directory=str(BASE_DIR / "templates"))

app.include_router(dashboard.router)
app.include_router(affiliates.router, prefix="/affiliates", tags=["Affiliates"])
app.include_router(content.router, prefix="/content", tags=["Content"])
app.include_router(products.router, prefix="/products", tags=["Products"])
app.include_router(analytics.router, prefix="/analytics", tags=["Analytics"])


@app.on_event("startup")
def on_startup():
    init_db()


@app.get("/api/health")
def health_check():
    return {"status": "ok", "app": "Passive Income Automation Toolkit", "version": "1.0.0"}
