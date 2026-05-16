from sqlalchemy.orm import Session
from sqlalchemy import func

from app.models import AffiliateProgram, AffiliateLink, ClickEvent


def get_program_stats(db: Session, program_id: int) -> dict:
    program = db.query(AffiliateProgram).filter_by(id=program_id).first()
    if not program:
        return {}

    total_clicks = (
        db.query(func.coalesce(func.sum(AffiliateLink.click_count), 0))
        .filter(AffiliateLink.program_id == program_id)
        .scalar()
    )
    total_conversions = (
        db.query(func.coalesce(func.sum(AffiliateLink.conversion_count), 0))
        .filter(AffiliateLink.program_id == program_id)
        .scalar()
    )
    total_revenue = (
        db.query(func.coalesce(func.sum(AffiliateLink.revenue), 0))
        .filter(AffiliateLink.program_id == program_id)
        .scalar()
    )

    return {
        "program_name": program.name,
        "total_links": len(program.links),
        "total_clicks": total_clicks,
        "total_conversions": total_conversions,
        "total_revenue": total_revenue,
        "conversion_rate": round(
            (total_conversions / total_clicks * 100) if total_clicks > 0 else 0, 2
        ),
    }


def get_top_performing_links(db: Session, limit: int = 10) -> list:
    links = (
        db.query(AffiliateLink)
        .filter(AffiliateLink.click_count > 0)
        .order_by(AffiliateLink.revenue.desc())
        .limit(limit)
        .all()
    )
    return [
        {
            "id": link.id,
            "label": link.label or link.short_code,
            "click_count": link.click_count,
            "conversion_count": link.conversion_count,
            "revenue": link.revenue,
            "conversion_rate": round(
                (link.conversion_count / link.click_count * 100)
                if link.click_count > 0
                else 0,
                2,
            ),
        }
        for link in links
    ]
