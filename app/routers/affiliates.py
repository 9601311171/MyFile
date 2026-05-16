import uuid
from fastapi import APIRouter, Request, Depends, Form, HTTPException
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
from pathlib import Path

from app.database import get_db
from app.models import AffiliateProgram, AffiliateLink, ClickEvent

router = APIRouter()
templates = Jinja2Templates(directory=str(Path(__file__).resolve().parent.parent / "templates"))


@router.get("/")
def list_affiliates(request: Request, db: Session = Depends(get_db)):
    programs = db.query(AffiliateProgram).order_by(AffiliateProgram.created_at.desc()).all()
    links = db.query(AffiliateLink).order_by(AffiliateLink.created_at.desc()).all()
    return templates.TemplateResponse(
        "affiliates.html",
        {"request": request, "programs": programs, "links": links},
    )


@router.post("/programs")
def create_program(
    name: str = Form(...),
    network: str = Form(""),
    commission_type: str = Form("percentage"),
    commission_rate: str = Form(""),
    cookie_duration_days: int = Form(30),
    signup_url: str = Form(""),
    notes: str = Form(""),
    db: Session = Depends(get_db),
):
    program = AffiliateProgram(
        name=name,
        network=network,
        commission_type=commission_type,
        commission_rate=commission_rate,
        cookie_duration_days=cookie_duration_days,
        signup_url=signup_url,
        notes=notes,
    )
    db.add(program)
    db.commit()
    return RedirectResponse(url="/affiliates", status_code=303)


@router.post("/programs/{program_id}/delete")
def delete_program(program_id: int, db: Session = Depends(get_db)):
    program = db.query(AffiliateProgram).filter_by(id=program_id).first()
    if not program:
        raise HTTPException(status_code=404, detail="Program not found")
    db.delete(program)
    db.commit()
    return RedirectResponse(url="/affiliates", status_code=303)


@router.post("/links")
def create_link(
    program_id: int = Form(...),
    url: str = Form(...),
    label: str = Form(""),
    destination_url: str = Form(""),
    db: Session = Depends(get_db),
):
    short_code = uuid.uuid4().hex[:8]
    link = AffiliateLink(
        program_id=program_id,
        url=url,
        short_code=short_code,
        label=label,
        destination_url=destination_url,
    )
    db.add(link)
    db.commit()
    return RedirectResponse(url="/affiliates", status_code=303)


@router.post("/links/{link_id}/delete")
def delete_link(link_id: int, db: Session = Depends(get_db)):
    link = db.query(AffiliateLink).filter_by(id=link_id).first()
    if not link:
        raise HTTPException(status_code=404, detail="Link not found")
    db.delete(link)
    db.commit()
    return RedirectResponse(url="/affiliates", status_code=303)


@router.get("/track/{short_code}")
def track_click(short_code: str, request: Request, db: Session = Depends(get_db)):
    link = db.query(AffiliateLink).filter_by(short_code=short_code, is_active=True).first()
    if not link:
        raise HTTPException(status_code=404, detail="Link not found")

    click = ClickEvent(
        link_id=link.id,
        ip_address=request.client.host if request.client else "",
        user_agent=request.headers.get("user-agent", ""),
        referrer=request.headers.get("referer", ""),
    )
    db.add(click)
    link.click_count += 1
    db.commit()

    return RedirectResponse(url=link.url, status_code=302)


# --- JSON API Endpoints ---

@router.get("/api/programs")
def api_list_programs(db: Session = Depends(get_db)):
    programs = db.query(AffiliateProgram).all()
    return [
        {
            "id": p.id,
            "name": p.name,
            "network": p.network,
            "commission_type": p.commission_type,
            "commission_rate": p.commission_rate,
            "cookie_duration_days": p.cookie_duration_days,
            "is_active": p.is_active,
            "link_count": len(p.links),
        }
        for p in programs
    ]


@router.get("/api/links")
def api_list_links(db: Session = Depends(get_db)):
    links = db.query(AffiliateLink).all()
    return [
        {
            "id": l.id,
            "program_id": l.program_id,
            "url": l.url,
            "short_code": l.short_code,
            "label": l.label,
            "click_count": l.click_count,
            "conversion_count": l.conversion_count,
            "revenue": l.revenue,
            "is_active": l.is_active,
        }
        for l in links
    ]
