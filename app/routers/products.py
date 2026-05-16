from fastapi import APIRouter, Request, Depends, Form, HTTPException
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
from pathlib import Path

from app.database import get_db
from app.models import DigitalProduct

router = APIRouter()
templates = Jinja2Templates(directory=str(Path(__file__).resolve().parent.parent / "templates"))


@router.get("/")
def list_products(request: Request, db: Session = Depends(get_db)):
    products = db.query(DigitalProduct).order_by(DigitalProduct.created_at.desc()).all()
    return templates.TemplateResponse(
        "products.html",
        {"request": request, "products": products},
    )


@router.post("/")
def create_product(
    name: str = Form(...),
    product_type: str = Form("ebook"),
    description: str = Form(""),
    price: float = Form(0.0),
    currency: str = Form("USD"),
    platform: str = Form(""),
    product_url: str = Form(""),
    db: Session = Depends(get_db),
):
    product = DigitalProduct(
        name=name,
        product_type=product_type,
        description=description,
        price=price,
        currency=currency,
        platform=platform,
        product_url=product_url,
    )
    db.add(product)
    db.commit()
    return RedirectResponse(url="/products", status_code=303)


@router.post("/{product_id}/record-sale")
def record_sale(
    product_id: int,
    quantity: int = Form(1),
    db: Session = Depends(get_db),
):
    product = db.query(DigitalProduct).filter_by(id=product_id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    product.sales_count += quantity
    product.total_revenue += product.price * quantity
    db.commit()
    return RedirectResponse(url="/products", status_code=303)


@router.post("/{product_id}/delete")
def delete_product(product_id: int, db: Session = Depends(get_db)):
    product = db.query(DigitalProduct).filter_by(id=product_id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    db.delete(product)
    db.commit()
    return RedirectResponse(url="/products", status_code=303)


# --- JSON API ---

@router.get("/api/items")
def api_list_products(db: Session = Depends(get_db)):
    products = db.query(DigitalProduct).all()
    return [
        {
            "id": p.id,
            "name": p.name,
            "product_type": p.product_type,
            "price": p.price,
            "currency": p.currency,
            "sales_count": p.sales_count,
            "total_revenue": p.total_revenue,
            "platform": p.platform,
            "is_active": p.is_active,
        }
        for p in products
    ]
