"""
Scheduler service for automated tasks.

This module provides scheduling capabilities for:
- Periodic analytics collection
- Content publishing at scheduled times
- Revenue report generation

To enable scheduling, set ENABLE_SCHEDULER=true in your .env file.
The scheduler uses APScheduler for background task execution.
"""

from datetime import datetime, timezone

from sqlalchemy.orm import Session

from app.models import ContentItem


def publish_scheduled_content(db: Session) -> int:
    now = datetime.now(timezone.utc)
    items = (
        db.query(ContentItem)
        .filter(
            ContentItem.status == "scheduled",
            ContentItem.scheduled_at <= now,
        )
        .all()
    )
    count = 0
    for item in items:
        item.status = "published"
        item.published_at = now
        count += 1
    if count > 0:
        db.commit()
    return count
