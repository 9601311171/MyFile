from sqlalchemy.orm import Session
from sqlalchemy import func

from app.models import AffiliateLink, DigitalProduct, RevenueEntry


def get_revenue_summary(db: Session) -> dict:
    affiliate_revenue = (
        db.query(func.coalesce(func.sum(AffiliateLink.revenue), 0)).scalar()
    )
    product_revenue = (
        db.query(func.coalesce(func.sum(DigitalProduct.total_revenue), 0)).scalar()
    )
    recorded_revenue = (
        db.query(func.coalesce(func.sum(RevenueEntry.amount), 0)).scalar()
    )

    return {
        "affiliate_revenue": affiliate_revenue,
        "product_revenue": product_revenue,
        "recorded_revenue": recorded_revenue,
        "total_revenue": affiliate_revenue + product_revenue + recorded_revenue,
    }


def get_revenue_by_source_type(db: Session) -> list:
    results = (
        db.query(
            RevenueEntry.source_type,
            func.sum(RevenueEntry.amount).label("total"),
            func.count(RevenueEntry.id).label("count"),
        )
        .group_by(RevenueEntry.source_type)
        .all()
    )
    return [
        {"source_type": r.source_type, "total": r.total, "count": r.count}
        for r in results
    ]
