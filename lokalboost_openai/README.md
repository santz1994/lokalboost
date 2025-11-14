# 🤖 LokalBoost AI - OpenAI Edition (Production Ready)

**Model AI Terbaik untuk Kualitas Maksimal**

---

## 🎯 Tentang Variant Ini

Menggunakan **OpenAI GPT-4o** untuk kualitas terbaik:
- ✅ **Kualitas terbaik** - GPT-4o paling pintar
- ✅ **Bahasa Indonesia sempurna** - Native support
- ✅ **Reliable & Stable** - 99.9% uptime
- ✅ **Production ready** - Sudah dipercaya jutaan app
- ⚠️ **Berbayar** - $0.50/1000 requests (~Rp 8,000)

**Model yang tersedia:**
- `gpt-4o` - Balanced (speed + quality) ✅ Direkomendasikan
- `gpt-4o-mini` - Lebih murah ($0.15/1000 req)
- `gpt-4-turbo` - Paling pintar (tapi lebih mahal)

---

## 🚀 Quick Start

### 1. Daftar OpenAI

1. Kunjungi: https://platform.openai.com/signup
2. Sign up (dapat $5 credit gratis untuk trial)
3. Add payment method (credit card)
4. Buat API Key di dashboard
5. Copy API key (format: `sk-proj-...` atau `sk-...`)

### 2. Update API Key

Edit file `.env`:
```bash
AI_PROVIDER=openai
OPENAI_API_KEY=sk-proj-xxxxxxxxxxxxxxxxxxxxxxxxxxxxx
```

### 3. Jalankan Docker

```powershell
cd D:\Project\Unicorn\lokalboost_openai
docker-compose up --build -d
```

### 4. Test API

```powershell
# Cek status
curl http://localhost:8002/api/v1/ai/status

# Test Review Agent
$body = @{
    business_name = "Kopi Senja"
    reviewer_name = "Budi"
    rating = 4
    review_text = "Kopinya enak, tempatnya nyaman. Recommended!"
} | ConvertTo-Json

Invoke-RestMethod -Method Post -Uri "http://localhost:8002/api/v1/reviews/generate" -Body $body -ContentType "application/json"
```

---

## ⚙️ Konfigurasi

File `.env` sudah dikonfigurasi untuk OpenAI:

```bash
AI_PROVIDER=openai
OPENAI_API_KEY=sk-your-openai-api-key-here  # ← UBAH INI!
```

**Untuk ganti model:**

Edit `app/agents/agent_review_responder.py` & `agent_content_creator.py`:
```python
# Dari:
model="gpt-4o"

# Ke (lebih murah):
model="gpt-4o-mini"
```

---

## 💰 Estimasi Biaya

### Per Request

| Model | Input | Output | Total/Request |
|-------|-------|--------|---------------|
| **gpt-4o** | $0.0025 | $0.010 | **~$0.0005** (Rp 8) |
| **gpt-4o-mini** | $0.00015 | $0.0006 | **~$0.0002** (Rp 3) |
| **gpt-4-turbo** | $0.010 | $0.030 | **~$0.002** (Rp 32) |

### Per Bulan (estimasi 10,000 requests)

| Model | Biaya | Rupiah (Rp 16,000/$) |
|-------|-------|----------------------|
| **gpt-4o** | $5 | **Rp 80,000** |
| **gpt-4o-mini** | $2 | **Rp 32,000** |
| **gpt-4-turbo** | $20 | **Rp 320,000** |

**💡 Strategi Hemat:**
- Review reply: `gpt-4o-mini` (lebih simpel)
- Content creation: `gpt-4o` (perlu kreativitas)
- Save 50% cost dengan hybrid!

---

## 🔧 Troubleshooting

### Error 401: Incorrect API Key

API key salah. Pastikan:
- Copy dari https://platform.openai.com/api-keys
- Format lengkap: `sk-proj-...` atau `sk-...`
- Tidak ada spasi atau newline

### Error 429: Rate Limit Exceeded

Terlalu banyak request. Solusi:
- Tunggu 1 menit
- Upgrade tier: https://platform.openai.com/account/limits
- Implementasi rate limiting di app

### Error 402: Insufficient Quota

Habis credit. Solusi:
- Add payment method
- Top up balance di https://platform.openai.com/account/billing

### Response lambat

OpenAI biasanya ~2s. Jika lebih lambat:
- Cek network
- Ganti region (use VPN)
- Pakai model lebih kecil (gpt-4o-mini)

---

## 📊 Performance

| Model | Speed | Kualitas | Bahasa ID | Harga |
|-------|-------|----------|-----------|-------|
| gpt-4o | ~2s | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | $$ |
| gpt-4o-mini | ~1.5s | ⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | $ |
| gpt-4-turbo | ~3s | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | $$$ |

---

## 🌐 Endpoints

- **API**: http://localhost:8002
- **Swagger Docs**: http://localhost:8002/docs
- **Health Check**: http://localhost:8002/health
- **AI Status**: http://localhost:8002/api/v1/ai/status

---

## 🎯 Kapan Pakai Variant Ini?

✅ **Cocok untuk:**
- **Production app** dengan revenue
- Client premium (charge Rp 50K-100K/bulan)
- Demo ke enterprise client
- Butuh kualitas terbaik
- Sudah punya user base (> 100 user)

❌ **Tidak cocok untuk:**
- MVP awal (belum ada revenue)
- Free tier app
- Testing & development (pakai Mock/Ollama)
- Budget terbatas

---

## 💡 Strategi Bisnis

### Charge User untuk Cover Cost

**Model freemium:**
```
Free Tier:
- 10 review replies/bulan (Groq/Ollama)
- Cost: $0

Premium (Rp 99K/bulan):
- 100 review replies/bulan (OpenAI)
- 50 social posts/bulan
- Cost: ~$3 (Rp 48K)
- Profit: Rp 51K/user/bulan
```

**Model pay-per-use:**
```
Rp 5,000 per review reply
Rp 10,000 per social post

Cost: Rp 8/request (OpenAI)
Margin: 99% profit!
```

---

## 🚀 Optimisasi Cost

### 1. Caching
```python
# Simpan response untuk review serupa
# Save 70% cost!
```

### 2. Hybrid Model
```python
# Sederhana → gpt-4o-mini (Rp 3)
# Kompleks → gpt-4o (Rp 8)
# Save 50% cost!
```

### 3. Batching
```python
# Process 10 reviews sekaligus
# Reduce overhead
```

### 4. Fallback ke Groq
```python
# Jika OpenAI down → otomatis pakai Groq
# 100% uptime guaranteed
```

---

## 📈 Monitoring Usage

### Check Dashboard
https://platform.openai.com/usage

### Set Budget Alert
1. Buka: https://platform.openai.com/account/billing/limits
2. Set hard limit (e.g., $50/bulan)
3. Akan otomatis stop jika exceeded

### Track per User
Pakai `user` parameter di API call:
```python
response = client.chat.completions.create(
    model="gpt-4o",
    messages=[...],
    user="user_123"  # Track per user!
)
```

---

## 🔐 Security Best Practices

1. **Jangan commit API key** ke git
2. **Rotate key** setiap 3 bulan
3. **Set usage limits** di OpenAI dashboard
4. **Monitor anomaly** (sudden spike = breach)
5. **Gunakan project keys** (bukan user keys)

---

## 📚 Dokumentasi Lengkap

- OpenAI Docs: https://platform.openai.com/docs
- Pricing: https://openai.com/api/pricing
- LokalBoost Setup: [SETUP_AI_PROVIDERS.md](./SETUP_AI_PROVIDERS.md)
