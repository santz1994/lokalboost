from pydantic import BaseModel, Field
from typing import List, Optional


class ReviewInput(BaseModel):
    """
    Schema untuk input data ulasan dari pengguna atau Google API
    """
    business_name: str = Field(..., description="Nama bisnis UMKM")
    reviewer_name: Optional[str] = Field(None, description="Nama reviewer")
    rating: int = Field(..., ge=1, le=5, description="Rating 1-5 bintang")
    review_text: str = Field(..., description="Teks ulasan dari pelanggan")


class ReviewOutput(BaseModel):
    """
    Schema untuk output analisis dan draf balasan ulasan
    """
    sentiment: str = Field(..., description="Sentimen: Positif, Negatif, atau Campuran")
    keywords: List[str] = Field(..., description="Kata kunci penting dari ulasan")
    draft_reply: str = Field(..., description="Draf balasan yang siap digunakan")


class ReviewReplyResponse(BaseModel):
    """
    Schema untuk response API saat generate balasan ulasan
    """
    success: bool = Field(..., description="Status keberhasilan")
    data: Optional[ReviewOutput] = Field(None, description="Data hasil analisis")
    message: str = Field(..., description="Pesan response")
