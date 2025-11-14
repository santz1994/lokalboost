# 🦙 LokalBoost AI - Ollama Edition (Open Source Lokal)

**Model Open Source 100% Gratis Selamanya - Tidak Perlu Internet!**

---

## 🎯 Tentang Variant Ini

Menggunakan **Ollama** untuk menjalankan model AI lokal di komputer Anda:
- ✅ **Gratis selamanya** - Tidak ada batasan request
- ✅ **Privasi terjamin** - Data tidak keluar dari komputer Anda
- ✅ **Tidak perlu internet** - Setelah download model
- ✅ **Kustomisasi penuh** - Bisa fine-tune model sendiri

**Model yang didukung:**
- Llama 3.2 (3B) - Tercepat, RAM 8GB cukup ✅ Direkomendasikan
- Llama 3.1 (8B) - Balanced
- Qwen 2.5 (7B) - Bagus untuk Bahasa Indonesia
- Mistral (7B) - Alternatif

---

## 🚀 Quick Start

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

### 2. Pull Model

```bash
# Llama 3.2 (3B) - Recommended untuk mulai
ollama pull llama3.2

# ATAU model lain:
# ollama pull llama3.1:8b
# ollama pull qwen2.5:7b
# ollama pull mistral
```

### 3. Verifikasi Ollama Berjalan

```bash
ollama list
```

Seharusnya muncul model yang sudah di-pull.

### 4. Jalankan Docker

```powershell
cd D:\Project\Unicorn\lokalboost_ollama
docker-compose up --build -d
```

### 5. Test API

```powershell
# Cek status Ollama
curl http://localhost:8000/api/v1/ai/ollama-status

# Test Review Agent
$body = @{
    business_name = "Kopi Senja"
    reviewer_name = "Budi"
    rating = 2
    review_text = "Kopinya enak tapi pelayanan lama"
} | ConvertTo-Json

Invoke-RestMethod -Method Post -Uri "http://localhost:8000/api/v1/reviews/generate" -Body $body -ContentType "application/json"
```

---

## ⚙️ Konfigurasi

File `.env` sudah dikonfigurasi untuk Ollama:

```bash
AI_PROVIDER=ollama
OLLAMA_BASE_URL=http://host.docker.internal:11434
OLLAMA_MODEL=llama3.2
```

**Untuk ganti model:**
```bash
# Edit .env
OLLAMA_MODEL=llama3.1:8b

# Restart
docker-compose restart api worker
```

---

## 🔧 Troubleshooting

### Ollama tidak terdeteksi

```powershell
# Cek apakah Ollama berjalan
ollama serve

# Windows: pastikan service aktif di Task Manager
```

### Model belum di-download

```bash
ollama pull llama3.2
```

### Docker tidak bisa connect ke Ollama

Pastikan `.env` menggunakan:
```bash
OLLAMA_BASE_URL=http://host.docker.internal:11434
```

Bukan `http://localhost:11434`

---

## 📊 Performance

| Model | RAM | Speed | Kualitas |
|-------|-----|-------|----------|
| Llama 3.2 (3B) | 8GB | ~3s | ⭐⭐⭐⭐ |
| Llama 3.1 (8B) | 16GB | ~5s | ⭐⭐⭐⭐⭐ |
| Qwen 2.5 (7B) | 12GB | ~4s | ⭐⭐⭐⭐ |

---

## 🌐 Endpoints

- **API**: http://localhost:8000
- **Swagger Docs**: http://localhost:8000/docs
- **Health Check**: http://localhost:8000/health
- **AI Status**: http://localhost:8000/api/v1/ai/status

---

## 🎯 Kapan Pakai Variant Ini?

✅ **Cocok untuk:**
- Development & Testing
- Prototyping
- Privacy-sensitive use cases
- Tidak ada budget untuk API
- Ingin kontrol penuh atas model

❌ **Tidak cocok untuk:**
- Server tanpa GPU (akan lambat)
- Production dengan traffic tinggi
- Butuh response super cepat (<1 detik)

---

## 📚 Dokumentasi Lengkap

Lihat: [SETUP_AI_PROVIDERS.md](./SETUP_AI_PROVIDERS.md)
