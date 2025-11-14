# 🚀 LokalBoost AI - Multi-Variant Setup

Sekarang Anda punya **3 folder terpisah** dengan AI provider berbeda!

---

## 📁 Struktur Folder

```
D:\Project\Unicorn\
├── lokalboost_ollama/   ← Ollama (Local Open Source)
├── lokalboost_groq/     ← Groq (Free API 6000/hari)
└── lokalboost_openai/   ← OpenAI (Berbayar Premium)
```

---

## 🎯 Perbedaan Setiap Variant

| Variant | AI Provider | Port | Database | Redis | Status |
|---------|-------------|------|----------|-------|--------|
| **Ollama** | Ollama (Local) | 8000 | 5432 | 6379 | ✅ Siap |
| **Groq** | Groq API | 8001 | 5433 | 6380 | ⚠️ Perlu API key |
| **OpenAI** | OpenAI GPT-4o | 8002 | 5434 | 6381 | ⚠️ Perlu API key |

---

## 🚀 Cara Menjalankan

### Opsi 1: Jalankan Satu-Satu

```powershell
# Ollama variant
cd D:\Project\Unicorn\lokalboost_ollama
docker-compose up -d

# Groq variant
cd D:\Project\Unicorn\lokalboost_groq
docker-compose up -d

# OpenAI variant
cd D:\Project\Unicorn\lokalboost_openai
docker-compose up -d
```

### Opsi 2: Jalankan Semua Sekaligus

```powershell
# Ollama
cd D:\Project\Unicorn\lokalboost_ollama; docker-compose up -d

# Groq
cd D:\Project\Unicorn\lokalboost_groq; docker-compose up -d

# OpenAI
cd D:\Project\Unicorn\lokalboost_openai; docker-compose up -d
```

**Semua bisa jalan bersamaan karena pakai port berbeda!**

---

## 🌐 Access URLs

### API Endpoints
- **Ollama**: http://localhost:8000
- **Groq**: http://localhost:8001
- **OpenAI**: http://localhost:8002

### Swagger Docs
- **Ollama**: http://localhost:8000/docs
- **Groq**: http://localhost:8001/docs
- **OpenAI**: http://localhost:8002/docs

### Database
- **Ollama**: localhost:5432
- **Groq**: localhost:5433
- **OpenAI**: localhost:5434

---

## 🧪 Testing Semua Variant

### Test Ollama (Port 8000)
```powershell
$body = @{
    business_name = "Kopi Senja"
    reviewer_name = "Budi"
    rating = 5
    review_text = "Mantap!"
} | ConvertTo-Json

Invoke-RestMethod -Method Post -Uri "http://localhost:8000/api/v1/reviews/generate" -Body $body -ContentType "application/json"
```

### Test Groq (Port 8001)
```powershell
$body = @{
    business_name = "Kopi Senja"
    reviewer_name = "Budi"
    rating = 5
    review_text = "Mantap!"
} | ConvertTo-Json

Invoke-RestMethod -Method Post -Uri "http://localhost:8001/api/v1/reviews/generate" -Body $body -ContentType "application/json"
```

### Test OpenAI (Port 8002)
```powershell
$body = @{
    business_name = "Kopi Senja"
    reviewer_name = "Budi"
    rating = 5
    review_text = "Mantap!"
} | ConvertTo-Json

Invoke-RestMethod -Method Post -Uri "http://localhost:8002/api/v1/reviews/generate" -Body $body -ContentType "application/json"
```

---

## ⚙️ Konfigurasi Awal

### 1. Ollama Setup

```powershell
# Install Ollama
winget install Ollama.Ollama

# Download model
ollama pull llama3.2

# Jalankan
cd D:\Project\Unicorn\lokalboost_ollama
docker-compose up -d
```

### 2. Groq Setup

```powershell
# 1. Daftar gratis: https://console.groq.com
# 2. Dapat API key
# 3. Edit .env
cd D:\Project\Unicorn\lokalboost_groq
notepad .env
# Ubah: GROQ_API_KEY=gsk_xxxxx

# 4. Jalankan
docker-compose up -d
```

### 3. OpenAI Setup

```powershell
# 1. Daftar: https://platform.openai.com
# 2. Top up $5-10
# 3. Dapat API key
# 4. Edit .env
cd D:\Project\Unicorn\lokalboost_openai
notepad .env
# Ubah: OPENAI_API_KEY=sk-proj-xxxxx

# 5. Jalankan
docker-compose up -d
```

---

## 📊 Perbandingan Quick Reference

| Kriteria | Ollama | Groq | OpenAI |
|----------|--------|------|--------|
| **Setup Time** | 5 menit | 2 menit | 2 menit |
| **Cost** | Gratis selamanya | Gratis 6K/hari | ~$5/10K req |
| **Speed** | ~3s | ~1s | ~2s |
| **Quality** | ⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ |
| **Offline** | ✅ | ❌ | ❌ |
| **Privacy** | ✅ | ❌ | ❌ |
| **Production** | Beta | Beta | ✅ |

---

## 🎯 Rekomendasi Penggunaan

### Tahap MVP (Bulan 1-3)
```
✅ Gunakan: lokalboost_ollama atau lokalboost_groq
💰 Cost: $0
🎯 Goal: Validasi product-market fit
```

### Tahap Beta (Bulan 3-6)
```
✅ Gunakan: lokalboost_groq
💰 Cost: $0 (under 6K req/hari)
🎯 Goal: 20-50 user aktif
```

### Tahap Production (> Bulan 6)
```
✅ Gunakan: lokalboost_openai
💰 Cost: $50-200/bulan (charge user Rp 99K/bulan)
🎯 Goal: Scale ke 100-500 user
```

### Hybrid Strategy (Advanced)
```
Free users → Ollama/Groq
Premium users → OpenAI

Cost: Optimized
Quality: Best for premium
```

---

## 🛑 Stopping Containers

```powershell
# Stop semua
cd D:\Project\Unicorn\lokalboost_ollama; docker-compose down
cd D:\Project\Unicorn\lokalboost_groq; docker-compose down
cd D:\Project\Unicorn\lokalboost_openai; docker-compose down

# Stop salah satu
cd D:\Project\Unicorn\lokalboost_ollama; docker-compose down
```

---

## 📚 Dokumentasi Detail

Baca README.md di masing-masing folder:
- `lokalboost_ollama/README.md` - Setup Ollama lengkap
- `lokalboost_groq/README.md` - Setup Groq + tips hemat quota
- `lokalboost_openai/README.md` - Setup OpenAI + strategi bisnis

---

## 💡 Tips

1. **Development**: Pakai `lokalboost_ollama` (gratis, unlimited)
2. **Demo**: Pakai `lokalboost_groq` (tercepat)
3. **Production**: Pakai `lokalboost_openai` (best quality)
4. **Testing**: Jalankan semua 3 variant, compare hasilnya!

---

**Happy Coding! 🚀**
