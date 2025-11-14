"""
Ollama AI Provider - Model Open Source Lokal (Gratis Selamanya)
Mendukung: Llama 3.2, Mistral, Qwen, dll
"""
import json
import httpx
from typing import Optional
from app.core.config import settings


class OllamaProvider:
    """
    Provider untuk model open source via Ollama
    Install: https://ollama.com/download
    """
    
    def __init__(self, base_url: str = "http://localhost:11434", model: str = "llama3.2"):
        """
        Args:
            base_url: URL Ollama API (default: localhost:11434)
            model: Model yang digunakan (llama3.2, mistral, qwen2.5, dll)
        """
        self.base_url = base_url
        self.model = model
        self.client = httpx.Client(timeout=60.0)
    
    def _call_ollama(self, system_prompt: str, user_message: str) -> str:
        """
        Panggil Ollama API
        """
        try:
            response = self.client.post(
                f"{self.base_url}/api/generate",
                json={
                    "model": self.model,
                    "prompt": f"System: {system_prompt}\n\nUser: {user_message}\n\nAssistant:",
                    "stream": False,
                    "options": {
                        "temperature": 0.7,
                    }
                }
            )
            
            if response.status_code == 200:
                result = response.json()
                return result.get("response", "")
            else:
                raise Exception(f"Ollama error: {response.status_code}")
                
        except Exception as e:
            raise Exception(f"Failed to connect to Ollama: {str(e)}")
    
    def generate_review_reply(self, review_data: dict) -> dict:
        """
        Generate balasan ulasan menggunakan Ollama
        """
        system_prompt = """Anda adalah Manajer Customer Service profesional untuk UMKM Indonesia.
Tugas: Buat balasan ulasan dalam format JSON: {"sentiment": "Positif/Negatif", "keywords": ["kata1"], "draft_reply": "balasan"}

Aturan:
1. Sapa dengan "Halo Kak [Nama]"
2. Ucapkan terima kasih
3. Untuk rating 1-3: Minta maaf, validasi keluhan, tawarkan perbaikan
4. Untuk rating 4-5: Perkuat poin positif, undang kembali
5. Tutup dengan "Salam, Tim [Bisnis]"
"""
        
        user_message = f"""Bisnis: {review_data['business_name']}
Reviewer: {review_data.get('reviewer_name', 'Pelanggan')}
Rating: {review_data['rating']}/5
Ulasan: {review_data['review_text']}

Buatkan balasan dalam format JSON."""

        response_text = self._call_ollama(system_prompt, user_message)
        
        # Parse JSON dari response
        try:
            # Coba extract JSON dari response
            start = response_text.find('{')
            end = response_text.rfind('}') + 1
            if start >= 0 and end > start:
                json_str = response_text[start:end]
                result = json.loads(json_str)
                return result
            else:
                raise ValueError("No JSON found in response")
        except:
            # Fallback jika parsing gagal
            return {
                "sentiment": "Positif" if review_data['rating'] >= 4 else "Negatif",
                "keywords": ["service", "experience"],
                "draft_reply": response_text.strip()
            }
    
    def generate_social_content(self, content_data: dict) -> dict:
        """
        Generate konten media sosial menggunakan Ollama
        """
        system_prompt = """Anda adalah copywriter media sosial untuk UMKM Indonesia.
Buatkan konten dalam format JSON:
{
  "drafts": [
    {"platform": "Instagram", "caption": "..."},
    {"platform": "Facebook", "caption": "..."},
    {"platform": "X (Twitter)", "caption": "..."}
  ]
}

Gaya: Kasual, pakai emoji, ada CTA (Call-to-Action), hindari formal."""

        user_message = f"""Bisnis: {content_data['business_name']}
Jenis: {content_data['business_type']}
Lokasi: {content_data['business_location']}
Promo: {content_data['promo_detail']}
Target: {content_data['target_audience']}
Tone: {content_data['tone']}

Buatkan 3 caption untuk Instagram, Facebook, dan Twitter dalam format JSON."""

        response_text = self._call_ollama(system_prompt, user_message)
        
        # Parse JSON dari response
        try:
            start = response_text.find('{')
            end = response_text.rfind('}') + 1
            if start >= 0 and end > start:
                json_str = response_text[start:end]
                result = json.loads(json_str)
                return result
        except:
            # Fallback sederhana
            business = content_data['business_name']
            promo = content_data['promo_detail']
            location = content_data['business_location']
            
            return {
                "drafts": [
                    {
                        "platform": "Instagram",
                        "caption": f"🎉 {promo} di {business}!\n\nYuk mampir! 📍 {location}\n\n#{business.replace(' ', '')} #{location}"
                    },
                    {
                        "platform": "Facebook",
                        "caption": f"{promo}\n\nKunjungi {business} sekarang! Lokasi: {location}"
                    },
                    {
                        "platform": "X (Twitter)",
                        "caption": f"{promo} di {business}! 🎉\n#{business.replace(' ', '')}"
                    }
                ]
            }
    
    def check_connection(self) -> dict:
        """
        Cek apakah Ollama berjalan dan model tersedia
        """
        try:
            # Cek server
            response = self.client.get(f"{self.base_url}/api/tags")
            if response.status_code == 200:
                models = response.json().get("models", [])
                model_names = [m.get("name") for m in models]
                
                return {
                    "status": "connected",
                    "available_models": model_names,
                    "current_model": self.model,
                    "model_ready": any(self.model in name for name in model_names)
                }
            else:
                return {"status": "error", "message": "Ollama not responding"}
        except Exception as e:
            return {
                "status": "offline",
                "message": str(e),
                "help": "Install Ollama: https://ollama.com/download\nThen run: ollama pull llama3.2"
            }


# Singleton instance
ollama_provider = OllamaProvider()
