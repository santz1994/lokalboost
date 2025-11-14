from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from app.db.base import Base


class Business(Base):
    """
    Model untuk data UMKM
    """

    __tablename__ = "businesses"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False, index=True)
    business_type = Column(String(100), nullable=False)
    location = Column(String(100), nullable=False)
    contact_email = Column(String(255))
    contact_phone = Column(String(50))
    google_business_id = Column(String(255), unique=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(
        DateTime(timezone=True), server_default=func.now(), onupdate=func.now()
    )

    # Relationships
    reviews = relationship("Review", back_populates="business")
    posts = relationship("SocialPost", back_populates="business")
