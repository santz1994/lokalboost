from pydantic import BaseModel, Field
from typing import List, Optional


class SocialPostDraft(BaseModel):
    """
    Schema untuk satu draf postingan media sosial
    """
    platform: str = Field(..., description="Platform: Instagram, Facebook, X")
    caption: str = Field(..., description="Caption untuk postingan")


class ContentInput(BaseModel):
    """
    Schema untuk input pembuatan konten dari pengguna
    """
    business_name: str = Field(..., description="Nama bisnis UMKM")
    business_type: str = Field(..., description="Jenis bisnis (Kedai Kopi, dll)")
    business_location: str = Field(..., description="Lokasi kota bisnis")
    promo_detail: str = Field(..., description="Detail promosi/konten")
    target_audience: str = Field(
        ..., description="Target audiens (Mahasiswa, Pekerja, dll)"
    )
    tone: str = Field(
        default="Antusias", description="Tone konten (Antusias, Profesional, dll)"
    )


class ContentOutput(BaseModel):
    """
    Schema untuk output pembuatan konten media sosial
    """
    drafts: List[SocialPostDraft] = Field(
        ..., description="List draf konten untuk berbagai platform"
    )


class ContentGenerationResponse(BaseModel):
    """
    Schema untuk response API saat generate konten
    """
    success: bool = Field(..., description="Status keberhasilan")
    data: Optional[ContentOutput] = Field(None, description="Data draf konten")
    message: str = Field(..., description="Pesan response")
