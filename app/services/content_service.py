from sqlalchemy.orm import Session

from app.models import ContentItem


def get_content_stats(db: Session) -> dict:
    total = db.query(ContentItem).count()
    published = db.query(ContentItem).filter_by(status="published").count()
    draft = db.query(ContentItem).filter_by(status="draft").count()
    scheduled = db.query(ContentItem).filter_by(status="scheduled").count()

    return {
        "total": total,
        "published": published,
        "draft": draft,
        "scheduled": scheduled,
    }


def get_content_by_type(db: Session) -> dict:
    items = db.query(ContentItem).all()
    by_type: dict[str, int] = {}
    for item in items:
        by_type[item.content_type] = by_type.get(item.content_type, 0) + 1
    return by_type
