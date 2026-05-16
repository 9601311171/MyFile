from datetime import datetime, timezone
from fastapi import APIRouter, Request, Depends, Form
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
from sqlalchemy import func, extract
from pathlib import Path

from app.database import get_db
from app.models import (
    AffiliateLink,
    ClickEvent,
    ContentItem,
    DigitalProduct,
    RevenueEntry,
)

router = APIRouter()
templates = Jinja2Templates(directory=str(Path(__file__).resolve().parent.parent / "templates"))


@router.get("/")
def analytics_overview(request: Request, db: Session = Depends(get_db)):
    affiliate_revenue = (
        db.query(func.coalesce(func.sum(AffiliateLink.revenue), 0)).scalar()
    )
    product_revenue = (
        db.query(func.coalesce(func.sum(DigitalProduct.total_revenue), 0)).scalar()
    )
    recorded_revenue = (
        db.query(func.coalesce(func.sum(RevenueEntry.amount), 0)).scalar()
    )

    total_clicks = (
        db.query(func.coalesce(func.sum(AffiliateLink.click_count), 0)).scalar()
    )
    total_conversions = (
        db.query(func.coalesce(func.sum(AffiliateLink.conversion_count), 0)).scalar()
    )
    conversion_rate = (
        (total_conversions / total_clicks * 100) if total_clicks > 0 else 0
    )

    total_content = db.query(ContentItem).count()
    total_views = (
        db.query(func.coalesce(func.sum(ContentItem.views), 0)).scalar()
    )

    total_products = db.query(DigitalProduct).filter_by(is_active=True).count()
    total_sales = (
        db.query(func.coalesce(func.sum(DigitalProduct.sales_count), 0)).scalar()
    )

    revenue_entries = (
        db.query(RevenueEntry)
        .order_by(RevenueEntry.recorded_at.desc())
        .limit(20)
        .all()
    )

    revenue_by_source = (
        db.query(
            RevenueEntry.source_type,
            func.sum(RevenueEntry.amount).label("total"),
        )
        .group_by(RevenueEntry.source_type)
        .all()
    )

    return templates.TemplateResponse(
        "analytics.html",
        {
            "request": request,
            "affiliate_revenue": affiliate_revenue,
            "product_revenue": product_revenue,
            "recorded_revenue": recorded_revenue,
            "total_revenue": affiliate_revenue + product_revenue + recorded_revenue,
            "total_clicks": total_clicks,
            "total_conversions": total_conversions,
            "conversion_rate": round(conversion_rate, 2),
            "total_content": total_content,
            "total_views": total_views,
            "total_products": total_products,
            "total_sales": total_sales,
            "revenue_entries": revenue_entries,
            "revenue_by_source": revenue_by_source,
        },
    )


@router.post("/revenue")
def add_revenue_entry(
    source: str = Form(...),
    source_type: str = Form("other"),
    amount: float = Form(...),
    currency: str = Form("USD"),
    description: str = Form(""),
    db: Session = Depends(get_db),
):
    entry = RevenueEntry(
        source=source,
        source_type=source_type,
        amount=amount,
        currency=currency,
        description=description,
    )
    db.add(entry)
    db.commit()
    return RedirectResponse(url="/analytics", status_code=303)


# --- JSON API ---

@router.get("/api/summary")
def api_summary(db: Session = Depends(get_db)):
    affiliate_revenue = (
        db.query(func.coalesce(func.sum(AffiliateLink.revenue), 0)).scalar()
    )
    product_revenue = (
        db.query(func.coalesce(func.sum(DigitalProduct.total_revenue), 0)).scalar()
    )
    recorded_revenue = (
        db.query(func.coalesce(func.sum(RevenueEntry.amount), 0)).scalar()
    )
    total_clicks = (
        db.query(func.coalesce(func.sum(AffiliateLink.click_count), 0)).scalar()
    )
    total_conversions = (
        db.query(func.coalesce(func.sum(AffiliateLink.conversion_count), 0)).scalar()
    )

    return {
        "total_revenue": affiliate_revenue + product_revenue + recorded_revenue,
        "affiliate_revenue": affiliate_revenue,
        "product_revenue": product_revenue,
        "recorded_revenue": recorded_revenue,
        "total_clicks": total_clicks,
        "total_conversions": total_conversions,
        "conversion_rate": round(
            (total_conversions / total_clicks * 100) if total_clicks > 0 else 0, 2
        ),
    }
