from fastapi import APIRouter, Request, Depends
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
from sqlalchemy import func
from pathlib import Path

from app.database import get_db
from app.models import (
    AffiliateProgram,
    AffiliateLink,
    ContentItem,
    DigitalProduct,
    RevenueEntry,
)

router = APIRouter()
templates = Jinja2Templates(directory=str(Path(__file__).resolve().parent.parent / "templates"))


@router.get("/")
def dashboard(request: Request, db: Session = Depends(get_db)):
    total_affiliate_revenue = (
        db.query(func.coalesce(func.sum(AffiliateLink.revenue), 0)).scalar()
    )
    total_product_revenue = (
        db.query(func.coalesce(func.sum(DigitalProduct.total_revenue), 0)).scalar()
    )
    total_recorded_revenue = (
        db.query(func.coalesce(func.sum(RevenueEntry.amount), 0)).scalar()
    )
    total_revenue = total_affiliate_revenue + total_product_revenue + total_recorded_revenue

    active_programs = db.query(AffiliateProgram).filter_by(is_active=True).count()
    total_links = db.query(AffiliateLink).filter_by(is_active=True).count()
    total_clicks = (
        db.query(func.coalesce(func.sum(AffiliateLink.click_count), 0)).scalar()
    )
    total_conversions = (
        db.query(func.coalesce(func.sum(AffiliateLink.conversion_count), 0)).scalar()
    )

    content_published = db.query(ContentItem).filter_by(status="published").count()
    content_draft = db.query(ContentItem).filter_by(status="draft").count()
    content_scheduled = db.query(ContentItem).filter_by(status="scheduled").count()

    active_products = db.query(DigitalProduct).filter_by(is_active=True).count()
    total_sales = (
        db.query(func.coalesce(func.sum(DigitalProduct.sales_count), 0)).scalar()
    )

    recent_revenue = (
        db.query(RevenueEntry)
        .order_by(RevenueEntry.recorded_at.desc())
        .limit(10)
        .all()
    )

    top_links = (
        db.query(AffiliateLink)
        .filter(AffiliateLink.click_count > 0)
        .order_by(AffiliateLink.revenue.desc())
        .limit(5)
        .all()
    )

    return templates.TemplateResponse(
        "dashboard.html",
        {
            "request": request,
            "total_revenue": total_revenue,
            "affiliate_revenue": total_affiliate_revenue,
            "product_revenue": total_product_revenue,
            "recorded_revenue": total_recorded_revenue,
            "active_programs": active_programs,
            "total_links": total_links,
            "total_clicks": total_clicks,
            "total_conversions": total_conversions,
            "content_published": content_published,
            "content_draft": content_draft,
            "content_scheduled": content_scheduled,
            "active_products": active_products,
            "total_sales": total_sales,
            "recent_revenue": recent_revenue,
            "top_links": top_links,
        },
    )
