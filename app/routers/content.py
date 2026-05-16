from datetime import datetime, timezone
from fastapi import APIRouter, Request, Depends, Form, HTTPException
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
from pathlib import Path

from app.database import get_db
from app.models import ContentItem

router = APIRouter()
templates = Jinja2Templates(directory=str(Path(__file__).resolve().parent.parent / "templates"))


@router.get("/")
def list_content(request: Request, db: Session = Depends(get_db)):
    items = db.query(ContentItem).order_by(ContentItem.created_at.desc()).all()
    return templates.TemplateResponse(
        "content.html",
        {"request": request, "items": items},
    )


@router.post("/")
def create_content(
    title: str = Form(...),
    content_type: str = Form("blog_post"),
    body: str = Form(""),
    meta_description: str = Form(""),
    keywords: str = Form(""),
    status: str = Form("draft"),
    db: Session = Depends(get_db),
):
    published_at = None
    if status == "published":
        published_at = datetime.now(timezone.utc)

    item = ContentItem(
        title=title,
        content_type=content_type,
        body=body,
        meta_description=meta_description,
        keywords=keywords,
        status=status,
        published_at=published_at,
    )
    db.add(item)
    db.commit()
    return RedirectResponse(url="/content", status_code=303)


@router.get("/{item_id}")
def view_content(item_id: int, request: Request, db: Session = Depends(get_db)):
    item = db.query(ContentItem).filter_by(id=item_id).first()
    if not item:
        raise HTTPException(status_code=404, detail="Content not found")
    return templates.TemplateResponse(
        "content_detail.html",
        {"request": request, "item": item},
    )


@router.post("/{item_id}/publish")
def publish_content(item_id: int, db: Session = Depends(get_db)):
    item = db.query(ContentItem).filter_by(id=item_id).first()
    if not item:
        raise HTTPException(status_code=404, detail="Content not found")
    item.status = "published"
    item.published_at = datetime.now(timezone.utc)
    db.commit()
    return RedirectResponse(url="/content", status_code=303)


@router.post("/{item_id}/delete")
def delete_content(item_id: int, db: Session = Depends(get_db)):
    item = db.query(ContentItem).filter_by(id=item_id).first()
    if not item:
        raise HTTPException(status_code=404, detail="Content not found")
    db.delete(item)
    db.commit()
    return RedirectResponse(url="/content", status_code=303)


# --- JSON API ---

@router.get("/api/items")
def api_list_content(db: Session = Depends(get_db)):
    items = db.query(ContentItem).order_by(ContentItem.created_at.desc()).all()
    return [
        {
            "id": i.id,
            "title": i.title,
            "content_type": i.content_type,
            "status": i.status,
            "views": i.views,
            "estimated_revenue": i.estimated_revenue,
            "created_at": i.created_at.isoformat() if i.created_at else None,
            "published_at": i.published_at.isoformat() if i.published_at else None,
        }
        for i in items
    ]
