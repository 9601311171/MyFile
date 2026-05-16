from datetime import datetime, timezone
from sqlalchemy import Column, Integer, String, Float, DateTime, Text, Boolean, ForeignKey
from sqlalchemy.orm import relationship

from app.database import Base


def utcnow():
    return datetime.now(timezone.utc)


class AffiliateProgram(Base):
    __tablename__ = "affiliate_programs"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    network = Column(String(255), default="")
    commission_type = Column(String(50), default="percentage")
    commission_rate = Column(String(100), default="")
    cookie_duration_days = Column(Integer, default=30)
    signup_url = Column(String(500), default="")
    notes = Column(Text, default="")
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=utcnow)
    updated_at = Column(DateTime, default=utcnow, onupdate=utcnow)

    links = relationship("AffiliateLink", back_populates="program", cascade="all, delete-orphan")


class AffiliateLink(Base):
    __tablename__ = "affiliate_links"

    id = Column(Integer, primary_key=True, index=True)
    program_id = Column(Integer, ForeignKey("affiliate_programs.id"), nullable=False)
    url = Column(String(1000), nullable=False)
    short_code = Column(String(50), unique=True, index=True)
    label = Column(String(255), default="")
    destination_url = Column(String(1000), default="")
    click_count = Column(Integer, default=0)
    conversion_count = Column(Integer, default=0)
    revenue = Column(Float, default=0.0)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=utcnow)
    updated_at = Column(DateTime, default=utcnow, onupdate=utcnow)

    program = relationship("AffiliateProgram", back_populates="links")
    clicks = relationship("ClickEvent", back_populates="link", cascade="all, delete-orphan")


class ClickEvent(Base):
    __tablename__ = "click_events"

    id = Column(Integer, primary_key=True, index=True)
    link_id = Column(Integer, ForeignKey("affiliate_links.id"), nullable=False)
    ip_address = Column(String(45), default="")
    user_agent = Column(String(500), default="")
    referrer = Column(String(500), default="")
    converted = Column(Boolean, default=False)
    revenue = Column(Float, default=0.0)
    clicked_at = Column(DateTime, default=utcnow)

    link = relationship("AffiliateLink", back_populates="clicks")


class ContentItem(Base):
    __tablename__ = "content_items"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(500), nullable=False)
    content_type = Column(String(50), default="blog_post")
    body = Column(Text, default="")
    meta_description = Column(String(300), default="")
    keywords = Column(String(500), default="")
    status = Column(String(50), default="draft")
    scheduled_at = Column(DateTime, nullable=True)
    published_at = Column(DateTime, nullable=True)
    views = Column(Integer, default=0)
    estimated_revenue = Column(Float, default=0.0)
    created_at = Column(DateTime, default=utcnow)
    updated_at = Column(DateTime, default=utcnow, onupdate=utcnow)


class DigitalProduct(Base):
    __tablename__ = "digital_products"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    product_type = Column(String(50), default="ebook")
    description = Column(Text, default="")
    price = Column(Float, default=0.0)
    currency = Column(String(10), default="USD")
    sales_count = Column(Integer, default=0)
    total_revenue = Column(Float, default=0.0)
    platform = Column(String(100), default="")
    product_url = Column(String(500), default="")
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=utcnow)
    updated_at = Column(DateTime, default=utcnow, onupdate=utcnow)


class RevenueEntry(Base):
    __tablename__ = "revenue_entries"

    id = Column(Integer, primary_key=True, index=True)
    source = Column(String(100), nullable=False)
    source_type = Column(String(50), default="affiliate")
    amount = Column(Float, default=0.0)
    currency = Column(String(10), default="USD")
    description = Column(String(500), default="")
    recorded_at = Column(DateTime, default=utcnow)
    period_start = Column(DateTime, nullable=True)
    period_end = Column(DateTime, nullable=True)
