from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey, Boolean
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from app.db.base import Base


class Review(Base):
    """
    Model untuk data ulasan pelanggan
    """

    __tablename__ = "reviews"

    id = Column(Integer, primary_key=True, index=True)
    business_id = Column(Integer, ForeignKey("businesses.id"), nullable=False)
    reviewer_name = Column(String(255))
    rating = Column(Integer, nullable=False)
    review_text = Column(Text, nullable=False)
    sentiment = Column(String(50))
    is_new = Column(Boolean, default=True)
    google_review_id = Column(String(255), unique=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    # Relationships
    business = relationship("Business", back_populates="reviews")
    reply = relationship("ReviewReply", back_populates="review", uselist=False)


class ReviewReply(Base):
    """
    Model untuk draf balasan ulasan
    """

    __tablename__ = "review_replies"

    id = Column(Integer, primary_key=True, index=True)
    review_id = Column(
        Integer, ForeignKey("reviews.id"), nullable=False, unique=True
    )
    draft_text = Column(Text, nullable=False)
    keywords = Column(Text)
    is_approved = Column(Boolean, default=False)
    is_published = Column(Boolean, default=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    approved_at = Column(DateTime(timezone=True))
    published_at = Column(DateTime(timezone=True))

    # Relationships
    review = relationship("Review", back_populates="reply")
