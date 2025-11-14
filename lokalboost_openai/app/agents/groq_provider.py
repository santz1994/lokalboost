"""
Groq AI Provider - API Gratis dengan Model Open Source (Sangat Cepat!)
https://console.groq.com
"""
import json
import httpx
from typing import Optional


class GroqProvider:
    """
    Provider untuk Groq API (Gratis 6000 requests/hari)
    Model: Llama 3.1, Mixtral, Gemma, dll
    """
    
    def __init__(self, api_key: str, model: str = "llama-3.1-8b-instant"):
        """
        Args:
            api_key: Groq API Key (dari https://console.groq.com)
            model: llama-3.1-8b-instant, mixtral-8x7b-32768, gemma2-9b-it
        """
        self.api_key = api_key
        self.model = model
        self.base_url = "https://api.groq.com/openai/v1"
        self.client = httpx.Client(timeout=30.0)
    
    def _call_groq(self, system_prompt: str, user_message: str, json_mode: bool = True) -> str:
        """
        Panggil Groq API
        """
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
        
        payload = {
            "model": self.model,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_message}
            ],
            "temperature": 0.7,
            "max_tokens": 1024
        }
        
        if json_mode and "llama" in self.model.lower():
            payload["response_format"] = {"type": "json_object"}
        
        try:
            response = self.client.post(
                f"{self.base_url}/chat/completions",
                headers=headers,
                json=payload
            )
            
            if response.status_code == 200:
                result = response.json()
                return result["choices"][0]["message"]["content"]
            else:
                raise Exception(f"Groq API error: {response.status_code} - {response.text}")
                
        except Exception as e:
            raise Exception(f"Failed to call Groq API: {str(e)}")
    
    def generate_review_reply(self, review_data: dict) -> dict:
        """
        Generate balasan ulasan menggunakan Groq
        """
        system_prompt = """Anda adalah Manajer Customer Service profesional untuk UMKM Indonesia.

Tugas: Analisis ulasan dan buat balasan dalam format JSON:
{
  "sentiment": "Positif/Negatif/Campuran",
  "keywords": ["kata1", "kata2"],
  "draft_reply": "balasan lengkap"
}

Aturan Wajib:
1. Sapa dengan "Halo Kak [Nama]"
2. Ucapkan terima kasih
3. Rating 1-3 (Negatif): Minta maaf tulus, validasi keluhan, tawarkan perbaikan
4. Rating 4-5 (Positif): Perkuat poin positif, undang kembali
5. Tutup dengan "Salam hangat, Tim [Nama Bisnis]"
6. Bahasa: Sopan, profesional, hangat (bukan formal/kaku)"""

        user_message = json.dumps({
            "business_name": review_data['business_name'],
            "reviewer_name": review_data.get('reviewer_name', ''),
            "rating": review_data['rating'],
            "review_text": review_data['review_text']
        }, ensure_ascii=False)

        response_text = self._call_groq(system_prompt, user_message, json_mode=True)
        
        try:
            return json.loads(response_text)
        except:
            # Fallback parsing
            return {
                "sentiment": "Positif" if review_data['rating'] >= 4 else "Negatif",
                "keywords": ["service"],
                "draft_reply": response_text.strip()
            }
    
    def generate_social_content(self, content_data: dict) -> dict:
        """
        Generate konten media sosial menggunakan Groq
        """
        system_prompt = """Anda adalah copywriter media sosial ahli untuk UMKM Indonesia.

Gaya Bahasa:
- Kasual, ramah seperti teman
- Gunakan 1-3 emoji relevan
- Ada Call-to-Action jelas
- Hindari jargon marketing berlebihan

Output format JSON:
{
  "drafts": [
    {"platform": "Instagram", "caption": "..."},
    {"platform": "Facebook", "caption": "..."},
    {"platform": "X (Twitter)", "caption": "... (max 280 karakter)"}
  ]
}"""

        user_message = json.dumps({
            "business_name": content_data['business_name'],
            "business_type": content_data['business_type'],
            "business_location": content_data['business_location'],
            "promo_detail": content_data['promo_detail'],
            "target_audience": content_data['target_audience'],
            "tone": content_data['tone']
        }, ensure_ascii=False)

        response_text = self._call_groq(system_prompt, user_message, json_mode=True)
        
        try:
            return json.loads(response_text)
        except:
            # Fallback
            return {
                "drafts": [
                    {"platform": "Instagram", "caption": response_text[:500]},
                    {"platform": "Facebook", "caption": response_text[:500]},
                    {"platform": "X (Twitter)", "caption": response_text[:280]}
                ]
            }


# Factory function
def create_groq_provider(api_key: str) -> GroqProvider:
    """
    Factory untuk membuat Groq provider
    """
    return GroqProvider(api_key=api_key)
