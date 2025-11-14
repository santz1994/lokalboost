# ⚡ LokalBoost AI - Groq Edition (Free API Super Cepat)

**API Gratis dengan Model Open Source - 6000 Requests/Hari!**

---

## 🎯 Tentang Variant Ini

Menggunakan **Groq API** untuk inference super cepat:
- ✅ **Gratis 6000 requests/hari** - Lebih dari cukup untuk MVP
- ✅ **Super cepat** - Response ~1 detik (tercepat!)
- ✅ **Model open source** - Llama 3.1, Mixtral, Gemma2
- ✅ **Tidak perlu GPU** - Semua di cloud
- ✅ **Setup 2 menit** - Paling mudah!

**Model yang tersedia:**
- `llama-3.1-8b-instant` - Tercepat ✅ Direkomendasikan
- `llama-3.1-70b-versatile` - Paling pintar
- `mixtral-8x7b-32768` - Balanced
- `gemma2-9b-it` - Alternatif

---

## 🚀 Quick Start

### 1. Daftar Groq (Gratis!)

1. Kunjungi: https://console.groq.com
2. Sign up dengan Google/GitHub
3. Buat API Key di dashboard
4. Copy API key (format: `gsk_...`)

### 2. Update API Key

Edit file `.env`:
```bash
AI_PROVIDER=groq
GROQ_API_KEY=gsk_xxxxxxxxxxxxxxxxxxxxxxxxxxxxx
GROQ_MODEL=llama-3.1-8b-instant
```

### 3. Jalankan Docker

```powershell
cd D:\Project\Unicorn\lokalboost_groq
docker-compose up --build -d
```

### 4. Test API

```powershell
# Cek status
curl http://localhost:8001/api/v1/ai/status

# Test Review Agent
$body = @{
    business_name = "Kopi Senja"
    reviewer_name = "Budi"
    rating = 5
    review_text = "Mantap banget! Pelayanannya cepat dan kopinya enak."
} | ConvertTo-Json

Invoke-RestMethod -Method Post -Uri "http://localhost:8001/api/v1/reviews/generate" -Body $body -ContentType "application/json"
```

---

## ⚙️ Konfigurasi

File `.env` sudah dikonfigurasi untuk Groq:

```bash
AI_PROVIDER=groq
GROQ_API_KEY=gsk-your-groq-api-key-here  # ← UBAH INI!
GROQ_MODEL=llama-3.1-8b-instant
```

**Untuk ganti model:**
```bash
# Edit .env
GROQ_MODEL=llama-3.1-70b-versatile

# Restart
docker-compose restart api worker
```

---

## 💰 Limit Gratis

| Tier | Requests/Hari | Requests/Menit | Harga |
|------|---------------|----------------|-------|
| **Free** | 6,000 | 30 | $0 |
| **Pay-as-you-go** | Unlimited | 60 | $0.27/1M tokens |

**6000 requests/hari = 250 requests/jam = cukup untuk 20-30 user aktif!**

---

## 🔧 Troubleshooting

### Error 401: Unauthorized

API key salah. Pastikan:
- Copy paste dengan benar dari console.groq.com
- Format: `gsk_...`
- Tidak ada spasi

### Error 429: Rate Limit

Sudah mencapai limit gratis (6000/hari). Solusi:
- Tunggu 24 jam
- Upgrade ke paid tier
- Pakai variant lain (Ollama/Mock)

### Response lambat

Groq seharusnya sangat cepat (~1s). Jika lambat:
- Cek koneksi internet
- Coba model lain (llama-3.1-8b-instant tercepat)

---

## 📊 Performance

| Model | Speed | Kualitas | Konteks |
|-------|-------|----------|---------|
| llama-3.1-8b-instant | ~1s | ⭐⭐⭐⭐ | 8K tokens |
| llama-3.1-70b-versatile | ~2s | ⭐⭐⭐⭐⭐ | 8K tokens |
| mixtral-8x7b-32768 | ~1.5s | ⭐⭐⭐⭐ | 32K tokens |

---

## 🌐 Endpoints

- **API**: http://localhost:8001
- **Swagger Docs**: http://localhost:8001/docs
- **Health Check**: http://localhost:8001/health
- **AI Status**: http://localhost:8001/api/v1/ai/status

---

## 🎯 Kapan Pakai Variant Ini?

✅ **Cocok untuk:**
- **MVP & Beta testing** (< 50 user)
- Demo ke investor/client
- Development tanpa GPU
- Butuh response cepat
- Tidak mau setup kompleks

❌ **Tidak cocok untuk:**
- Production dengan > 100 user aktif
- Privacy-sensitive use cases (data ke cloud)
- Butuh fine-tuned model custom

---

## 💡 Tips Hemat Quota

1. **Caching**: Enable Redis caching untuk response duplikat
2. **Batch processing**: Group multiple requests
3. **Fallback**: Jika limit habis, auto-switch ke Ollama/Mock
4. **Monitor usage**: Cek dashboard Groq setiap hari

---

## 🚀 Upgrade Path

Jika 6000/hari tidak cukup:

```bash
# Option 1: Paid Groq ($0.27/1M tokens)
# Sangat murah! 1000 request = ~$0.01

# Option 2: Self-hosted Ollama
# Setup lokalboost_ollama variant

# Option 3: Hybrid (Groq + Ollama)
# Groq untuk user premium, Ollama untuk free tier
```

---

## 📚 Dokumentasi Lengkap

- Groq Docs: https://console.groq.com/docs
- LokalBoost Setup: [SETUP_AI_PROVIDERS.md](./SETUP_AI_PROVIDERS.md)
