from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey, Boolean
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from app.db.base import Base


class SocialPost(Base):
    """
    Model untuk draf postingan media sosial
    """

    __tablename__ = "social_posts"

    id = Column(Integer, primary_key=True, index=True)
    business_id = Column(Integer, ForeignKey("businesses.id"), nullable=False)
    platform = Column(String(50), nullable=False)
    caption = Column(Text, nullable=False)
    promo_detail = Column(Text)
    target_audience = Column(String(255))
    tone = Column(String(50))
    is_approved = Column(Boolean, default=False)
    is_published = Column(Boolean, default=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    approved_at = Column(DateTime(timezone=True))
    published_at = Column(DateTime(timezone=True))

    # Relationships
    business = relationship("Business", back_populates="posts")
