# LokalBoost AI - Setup Guide untuk Model Open Source

## 🎯 Pilihan AI Provider

LokalBoost AI mendukung 4 provider:

| Provider | Biaya | Kualitas | Setup |
|----------|-------|----------|-------|
| **Mock** | Gratis | Template | Sudah aktif (default) |
| **Ollama** | Gratis | ⭐⭐⭐⭐ | Perlu install |
| **Groq** | Gratis | ⭐⭐⭐⭐⭐ | Perlu API key |
| **OpenAI** | Berbayar | ⭐⭐⭐⭐⭐ | Perlu API key |

---

## 🚀 Setup Ollama (Local Open Source - GRATIS SELAMANYA)

### 1. Install Ollama

**Windows:**
```powershell
winget install Ollama.Ollama
```

**Mac:**
```bash
brew install ollama
```

**Linux:**
```bash
curl -fsSL https://ollama.com/install.sh | sh
```

### 2. Pull Model (Pilih salah satu)

```bash
# Llama 3.2 (3B) - Tercepat, RAM 8GB cukup
ollama pull llama3.2

# Llama 3.1 (8B) - Balanced
ollama pull llama3.1:8b

# Qwen 2.5 (7B) - Bagus untuk Bahasa Indonesia
ollama pull qwen2.5:7b

# Mistral (7B) - Alternatif bagus
ollama pull mistral
```

### 3. Update `.env`

```bash
AI_PROVIDER=ollama
OLLAMA_BASE_URL=http://host.docker.internal:11434
OLLAMA_MODEL=llama3.2
```

### 4. Restart Docker

```powershell
docker-compose restart api worker
```

### 5. Test

```powershell
curl http://localhost:8000/api/v1/ai/ollama-status
```

---

## ⚡ Setup Groq (API Gratis - 6000 requests/hari)

### 1. Daftar Groq

1. Kunjungi: https://console.groq.com
2. Sign up gratis
3. Buat API key di dashboard

### 2. Update `.env`

```bash
AI_PROVIDER=groq
GROQ_API_KEY=gsk_xxxxxxxxxxxxxxxxxxxxxxxxxxxxx
GROQ_MODEL=llama-3.1-8b-instant
```

**Model Groq yang tersedia:**
- `llama-3.1-8b-instant` - Tercepat (Recommended)
- `llama-3.1-70b-versatile` - Paling pintar
- `mixtral-8x7b-32768` - Balanced
- `gemma2-9b-it` - Alternatif

### 3. Restart Docker

```powershell
docker-compose restart api worker
```

### 4. Test

```powershell
curl http://localhost:8000/api/v1/ai/status
```

---

## 💰 Setup OpenAI (Berbayar - Kualitas Terbaik)

### 1. Daftar OpenAI

1. Kunjungi: https://platform.openai.com/signup
2. Dapat $5 credit gratis untuk trial
3. Buat API key

### 2. Update `.env`

```bash
AI_PROVIDER=openai
OPENAI_API_KEY=sk-proj-xxxxxxxxxxxxxxxxxxxxxxxxxxxxx
```

### 3. Restart Docker

```powershell
docker-compose restart api worker
```

---

## 🧪 Testing All Providers

### Cek Status Provider

```powershell
curl http://localhost:8000/api/v1/ai/status
```

### Test Review Agent

```powershell
$body = @{
    business_name = "Kopi Senja"
    reviewer_name = "Budi"
    rating = 2
    review_text = "Kopinya enak tapi pelayanan lama"
} | ConvertTo-Json

Invoke-RestMethod -Method Post -Uri "http://localhost:8000/api/v1/reviews/generate" -Body $body -ContentType "application/json"
```

### Test Content Agent

```powershell
$body = @{
    business_name = "Kopi Senja"
    business_type = "Kedai Kopi"
    business_location = "Bandung"
    promo_detail = "Diskon 50% semua menu"
    target_audience = "Mahasiswa"
    tone = "Antusias"
} | ConvertTo-Json

Invoke-RestMethod -Method Post -Uri "http://localhost:8000/api/v1/content/generate" -Body $body -ContentType "application/json"
```

---

## 📊 Perbandingan Performance

| Provider | Speed | Quality | Cost/1000 req | Indonesian |
|----------|-------|---------|---------------|------------|
| Mock | Instant | ⭐⭐ | Gratis | ⭐⭐⭐ |
| Ollama (Llama 3.2) | ~3s | ⭐⭐⭐⭐ | Gratis | ⭐⭐⭐ |
| Groq (Llama 3.1) | ~1s | ⭐⭐⭐⭐⭐ | Gratis | ⭐⭐⭐⭐ |
| OpenAI (GPT-4o) | ~2s | ⭐⭐⭐⭐⭐ | $0.50 | ⭐⭐⭐⭐⭐ |

---

## 🎯 Rekomendasi per Tahap

### MVP / Testing
✅ **Mock** - Sudah aktif, instant, gratis

### Beta (< 50 user)
✅ **Groq** - Gratis, cepat, kualitas bagus

### Production (< 100 user)
✅ **Groq** atau **Ollama** (self-hosted)

### Scale (> 100 user)
✅ **OpenAI** (charge user) atau **Ollama cluster**

---

## 🔧 Troubleshooting

### Ollama tidak connect
```powershell
# Cek apakah berjalan
ollama list

# Start Ollama service
ollama serve
```

### Groq rate limit
- Free tier: 6000 requests/hari
- Upgrade ke paid: $0.27/1M tokens

### Docker can't reach Ollama
Ganti di `.env`:
```bash
OLLAMA_BASE_URL=http://host.docker.internal:11434
```

---

**Dokumentasi lengkap:** http://localhost:8000/docs
