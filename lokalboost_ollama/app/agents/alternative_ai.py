"""
Alternative AI provider - menggunakan model lokal atau gratis
"""
import os
from typing import Optional


class AlternativeAIProvider:
    """
    Provider alternatif untuk testing tanpa OpenAI API
    Bisa menggunakan Ollama (lokal) atau API gratis lainnya
    """
    
    def __init__(self, provider: str = "mock"):
        """
        provider: 'openai', 'ollama', 'mock'
        """
        self.provider = provider
    
    def generate_review_reply(self, review_data: dict) -> dict:
        """Mock response untuk testing tanpa API key"""
        if review_data["rating"] <= 3:
            sentiment = "Negatif"
            draft_reply = f"""Halo Kak {review_data.get('reviewer_name', 'Pelanggan')},

Terima kasih banyak atas waktu Anda untuk memberikan ulasan. Kami mohon maaf yang sebesar-besarnya atas pengalaman tidak menyenangkan yang Anda alami.

Masukan dari Kakak sangat berharga dan akan kami gunakan untuk evaluasi internal dan perbaikan layanan kami agar bisa lebih baik ke depannya.

Kami berharap Kakak bersedia memberi kami kesempatan lagi di lain waktu untuk memberikan pelayanan yang jauh lebih baik.

Salam hangat,
Tim {review_data['business_name']}"""
        else:
            sentiment = "Positif"
            draft_reply = f"""Halo Kak {review_data.get('reviewer_name', 'Pelanggan')},

Terima kasih banyak atas ulasan bintang {review_data['rating']}-nya! Kami senang sekali Kakak puas dengan layanan kami.

Kami sangat menghargai pujian Kakak. Ditunggu kedatangannya lagi ya, Kak!

Salam,
Tim {review_data['business_name']}"""
        
        return {
            "sentiment": sentiment,
            "keywords": ["pelayanan", "pengalaman"],
            "draft_reply": draft_reply
        }
    
    def generate_social_content(self, content_data: dict) -> dict:
        """Mock response untuk content generation"""
        business = content_data['business_name']
        promo = content_data['promo_detail']
        location = content_data['business_location']
        
        return {
            "drafts": [
                {
                    "platform": "Instagram",
                    "caption": f"🎉 {promo} di {business}!\n\nYuk mampir dan nikmati promonya! 📍 {location}\n\n#{business.replace(' ', '')} #{location} #Promo"
                },
                {
                    "platform": "Facebook",
                    "caption": f"Kabar gembira! {promo}\n\nKunjungi {business} sekarang juga dan dapatkan penawaran spesial ini. Jangan sampai kehabisan!\n\nLokasi: {location}"
                },
                {
                    "platform": "X (Twitter)",
                    "caption": f"{promo} di {business}! 🎉\n\nLangsung datang aja ke {location}. Buruan!\n\n#{business.replace(' ', '')}"
                }
            ]
        }


# Singleton untuk mode mock/testing
mock_ai_provider = AlternativeAIProvider(provider="mock")
