# 🚀 LokalBoost AI - AI-Powered Marketing Automation for Indonesian SMEs

**Platform AI all-in-one untuk membantu UMKM Indonesia mengelola pemasaran digital dengan mudah.**

[![FastAPI](https://img.shields.io/badge/FastAPI-0.104.1-009688?logo=fastapi)](https://fastapi.tiangolo.com)
[![Python](https://img.shields.io/badge/Python-3.11-3776AB?logo=python)](https://www.python.org)
[![Docker](https://img.shields.io/badge/Docker-Enabled-2496ED?logo=docker)](https://www.docker.com)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

---

## 🎯 Tentang LokalBoost AI

LokalBoost AI adalah asisten pemasaran digital virtual yang dirancang khusus untuk UMKM Indonesia (kedai kopi, barbershop, salon, restoran, dll). Platform ini menggunakan AI untuk:

- ✅ **Membalas ulasan Google Maps** dengan balasan profesional dan empatik
- ✅ **Membuat konten media sosial** (Instagram, Facebook, Twitter) yang menarik
- ✅ **Menganalisis sentimen pelanggan** untuk memahami feedback bisnis
- ✅ **Menghemat waktu 4 jam/minggu** menjadi hanya 15 menit untuk urusan marketing

### 💡 Masalah yang Diselesaikan

Pemilik UMKM sangat sibuk dengan operasional harian. Mereka tidak punya:
- ⏰ Waktu untuk mengelola media sosial dan membalas ulasan
- 💰 Budget untuk hire staff marketing khusus
- 🎓 Keahlian copywriting dan digital marketing

**LokalBoost AI adalah solusinya!**

---

## 🏗️ Arsitektur & Tech Stack

### Backend
- **FastAPI** 0.104.1 - Modern async web framework
- **Pydantic** 2.5.0 - Data validation dan settings management
- **SQLAlchemy** 2.0.23 - ORM untuk PostgreSQL
- **LangChain** 0.0.339 - AI framework untuk prompt management

### AI Providers (Multi-Provider Support)
- **OpenAI GPT-4o** - Production quality ($0.50/1K requests)
- **Groq API** - Free tier 6000 req/hari, super cepat (~1s)
- **Ollama** - Local open source (Llama 3.2, Qwen, Mistral)
- **Mock AI** - Testing tanpa API key

### Infrastructure
- **PostgreSQL** 15 - Database
- **Redis** 7 - Cache & message broker
- **Celery** 5.3.4 - Background task processing
- **Docker Compose** - Multi-service orchestration

### Development
- **VSCode Dev Containers** - Consistent development environment
- **Black** - Code formatting
- **Flake8** - Linting

---

## 📁 Struktur Project

```
lokalboost/
├── lokalboost_ai/       # Variant utama (development)
├── lokalboost_ollama/   # Ollama variant (Port 8000)
├── lokalboost_groq/     # Groq variant (Port 8001)
├── lokalboost_openai/   # OpenAI variant (Port 8002)
├── Instructions.md      # Blueprint lengkap proyek
├── Project Idea.md      # Ide bisnis dan monetization strategy
├── Structure.md         # Dokumentasi struktur file
└── MULTI_VARIANT_SETUP.md  # Panduan multi-variant setup
```

Setiap variant memiliki **AI provider berbeda** namun **code base identik**, sehingga bisa:
- ✅ Test semua provider secara paralel
- ✅ Compare performance dan quality
- ✅ Switch provider tanpa rewrite code

---

## 🚀 Quick Start

### Prerequisites

- Docker Desktop
- Git
- (Opsional) Ollama untuk local AI

### 1. Clone Repository

```bash
git clone https://github.com/santz1994/lokalboost.git
cd lokalboost
```

### 2. Pilih Variant

#### **Opsi A: Ollama (Gratis, Lokal)**

```bash
# Install Ollama
winget install Ollama.Ollama

# Download model
ollama pull llama3.2

# Jalankan
cd lokalboost_ollama
docker-compose up --build -d

# Test
curl http://localhost:8000/docs
```

#### **Opsi B: Groq (Gratis 6K/hari)**

```bash
# 1. Daftar gratis: https://console.groq.com
# 2. Dapat API key

cd lokalboost_groq
cp .env.example .env
# Edit .env: GROQ_API_KEY=gsk_xxxxx

docker-compose up --build -d
curl http://localhost:8001/docs
```

#### **Opsi C: OpenAI (Premium)**

```bash
# 1. Daftar: https://platform.openai.com
# 2. Top up $5-10

cd lokalboost_openai
cp .env.example .env
# Edit .env: OPENAI_API_KEY=sk-proj-xxxxx

docker-compose up --build -d
curl http://localhost:8002/docs
```

---

## 📚 API Endpoints

### Review Agent

**Generate balasan ulasan:**

```bash
POST /api/v1/reviews/generate

# Request Body:
{
  "business_name": "Kopi Senja",
  "reviewer_name": "Budi",
  "rating": 2,
  "review_text": "Kopinya enak tapi pelayanan lama"
}

# Response:
{
  "sentiment": "Negatif",
  "keywords": ["pelayanan lama"],
  "draft_reply": "Halo Kak Budi,\n\nTerima kasih atas ulasannya..."
}
```

### Content Agent

**Generate konten media sosial:**

```bash
POST /api/v1/content/generate

# Request Body:
{
  "business_name": "Kopi Senja",
  "business_type": "Kedai Kopi",
  "business_location": "Bandung",
  "promo_detail": "Diskon 50% semua menu kopi",
  "target_audience": "Mahasiswa",
  "tone": "Antusias"
}

# Response:
{
  "drafts": [
    {
      "platform": "Instagram",
      "caption": "🎉 DISKON 50% SEMUA KOPI! ☕️ Yuk mampir..."
    },
    {
      "platform": "Facebook",
      "caption": "Kabar gembira! Diskon besar-besaran..."
    },
    {
      "platform": "X (Twitter)",
      "caption": "DISKON 50%! Nggak pake syarat ribet..."
    }
  ]
}
```

### AI Configuration

```bash
GET /api/v1/ai/status          # Cek provider aktif
GET /api/v1/ai/ollama-status   # Cek koneksi Ollama
```

---

## 🧪 Testing

### Test dengan PowerShell

```powershell
# Review generation
$body = @{
    business_name = "Kopi Senja"
    reviewer_name = "Budi"
    rating = 5
    review_text = "Mantap!"
} | ConvertTo-Json

Invoke-RestMethod -Method Post -Uri "http://localhost:8000/api/v1/reviews/generate" -Body $body -ContentType "application/json"

# Content generation
$body = @{
    business_name = "Kopi Senja"
    business_type = "Kedai Kopi"
    business_location = "Bandung"
    promo_detail = "Diskon 50%"
    target_audience = "Mahasiswa"
    tone = "Antusias"
} | ConvertTo-Json

Invoke-RestMethod -Method Post -Uri "http://localhost:8000/api/v1/content/generate" -Body $body -ContentType "application/json"
```

---

## 📊 Perbandingan AI Providers

| Provider | Cost | Speed | Quality | Use Case |
|----------|------|-------|---------|----------|
| **Mock** | Gratis | Instant | ⭐⭐ | Testing |
| **Ollama** | Gratis | ~3s | ⭐⭐⭐⭐ | Development |
| **Groq** | Gratis 6K/day | ~1s | ⭐⭐⭐⭐⭐ | MVP/Beta |
| **OpenAI** | $0.50/1K | ~2s | ⭐⭐⭐⭐⭐ | Production |

---

## 💰 Business Model

### Target Market
Kedai kopi, barbershop, salon, restoran kecil di Indonesia dengan < 10 karyawan.

### Pricing Strategy

**Freemium:**
- 5 post AI/bulan
- Review monitoring (no AI reply)

**PRO (Rp 149K/bulan):**
- Unlimited AI posts
- AI review replies
- 3 social profiles
- Google Maps optimization

**PREMIUM (Rp 399K/bulan):**
- All PRO features
- Competitor analysis
- FB/IG Ads integration
- Priority support

### Revenue Projection

- 100 users × Rp 149K = **Rp 14,9 juta/bulan**
- Cost (Groq/Ollama): **Rp 0**
- **Profit margin: 95%+**

---

## 🛠️ Development

### Setup Dev Container (VSCode)

1. Buka folder di VSCode:
   ```bash
   code lokalboost_ollama
   ```

2. VSCode detect `.devcontainer/`
3. Klik "Reopen in Container"
4. Auto-install dependencies & extensions

### Environment Variables

```bash
# Database
DB_USER=lokalboost
DB_PASS=your-password
DB_NAME=lokalboost_db
DB_HOST=db
DB_PORT=5432

# AI Provider Selection
AI_PROVIDER=mock  # mock, ollama, groq, openai

# OpenAI
OPENAI_API_KEY=sk-proj-xxxxx

# Groq
GROQ_API_KEY=gsk_xxxxx
GROQ_MODEL=llama-3.1-8b-instant

# Ollama
OLLAMA_BASE_URL=http://host.docker.internal:11434
OLLAMA_MODEL=llama3.2

# Celery
CELERY_BROKER_URL=redis://redis:6379/0
CELERY_RESULT_BACKEND=redis://redis:6379/0
```

### Run Locally (Without Docker)

```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run API
uvicorn app.main:app --reload

# Run Celery worker (separate terminal)
celery -A app.worker.celery_app worker --loglevel=info
```

---

## 📖 Documentation

- **[Instructions.md](Instructions.md)** - Blueprint lengkap (agent prompts, architecture)
- **[Structure.md](Structure.md)** - Struktur file dan folder
- **[TECH_STACK.md](lokalboost_ai/TECH_STACK.md)** - Tech stack documentation
- **[SETUP_AI_PROVIDERS.md](lokalboost_ai/SETUP_AI_PROVIDERS.md)** - Setup Ollama, Groq, OpenAI
- **[MULTI_VARIANT_SETUP.md](MULTI_VARIANT_SETUP.md)** - Multi-variant deployment guide

---

## 🗺️ Roadmap

### Phase 1: MVP (✅ Done)
- [x] Review sentiment analysis + reply generation
- [x] Social media content generation
- [x] Multi-provider AI support (OpenAI, Groq, Ollama, Mock)
- [x] Docker containerization
- [x] REST API with FastAPI
- [x] Background tasks with Celery

### Phase 2: Integration (In Progress)
- [ ] Google Business Profile API integration
- [ ] Facebook/Instagram Graph API
- [ ] Database migrations (Alembic)
- [ ] User authentication & multi-tenancy

### Phase 3: Frontend
- [ ] Next.js dashboard
- [ ] Real-time notifications (WebSocket)
- [ ] Analytics & insights
- [ ] Mobile-responsive design

### Phase 4: Advanced Features
- [ ] Proactive content suggestions (local events)
- [ ] Competitor analysis
- [ ] Vector database for personalization (pgvector)
- [ ] A/B testing for content

### Phase 5: Scale
- [ ] Multi-language support
- [ ] White-label solution
- [ ] API for third-party integrations
- [ ] Enterprise features

---

## 🤝 Contributing

Contributions are welcome! Please:

1. Fork the repository
2. Create feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit changes (`git commit -m 'Add AmazingFeature'`)
4. Push to branch (`git push origin feature/AmazingFeature`)
5. Open Pull Request

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 👨‍💻 Author

**Santz**  
- GitHub: [@santz1994](https://github.com/santz1994)
- Email: santz1994@example.com

---

## 🙏 Acknowledgments

- OpenAI for GPT-4o API
- Groq for free inference API
- Ollama for local LLM support
- FastAPI community
- LangChain framework

---

## 📞 Support

Butuh bantuan? Silakan:
- 📧 Email: support@lokalboost.ai
- 💬 Open an issue di GitHub
- 📚 Baca dokumentasi lengkap di repo

---

**Made with ❤️ for Indonesian SMEs**
