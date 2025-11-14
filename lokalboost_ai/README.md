# LokalBoost AI

Platform AI all-in-one yang dirancang khusus untuk Usaha Mikro, Kecil, dan Menengah (UMKM) lokal di Indonesia.

## 🎯 Tentang Proyek

**LokalBoost AI** bertindak sebagai "Manajer Pemasaran AI" virtual untuk pemilik UMKM. Dengan satu aplikasi, pemilik usaha dapat mengotomatiskan 80% tugas pemasaran digital mereka hanya dalam 15 menit per minggu.

### Masalah yang Diselesaikan
Pemilik UMKM sangat sibuk dengan operasional harian. Mereka tidak punya waktu, anggaran, atau keahlian untuk mengelola pemasaran digital mereka (media sosial, Google Maps, ulasan pelanggan, promosi) secara efektif.

### Solusi
Platform ini menyediakan:
- **AI Content Generator**: Membuat caption media sosial dengan hashtag lokal yang relevan
- **Google Maps Optimizer**: Memantau dan menyarankan balasan ulasan pelanggan
- **Reputation Manager**: Mengumpulkan dan menganalisis ulasan dari berbagai platform
- **Local Event Scheduler**: Menyarankan promosi berdasarkan event lokal

## 🛠️ Tech Stack

- **Backend**: FastAPI (Python 3.11)
- **Database**: PostgreSQL 15
- **Cache/Message Broker**: Redis 7
- **Background Tasks**: Celery
- **AI**: OpenAI API, LangChain
- **Containerization**: Docker & Docker Compose

## 📁 Struktur Proyek

```
lokalboost_ai/
├── .docker/              # Konfigurasi Docker
├── .vscode/              # Konfigurasi VSCode
├── app/
│   ├── api/              # API endpoints
│   ├── agents/           # AI agents (logic & prompts)
│   ├── core/             # Konfigurasi inti
│   ├── db/               # Database models & koneksi
│   ├── schemas/          # Pydantic schemas
│   ├── services/         # Integrasi API eksternal
│   ├── worker/           # Celery tasks
│   └── main.py           # Entry point FastAPI
├── docker-compose.yml    # Orchestration services
├── requirements.txt      # Python dependencies
└── .env                  # Environment variables
```

## 🚀 Memulai Proyek

### Prasyarat
- Docker & Docker Compose
- Git
- VSCode (Recommended)

### Instalasi

1. **Clone repository**
   ```bash
   git clone <repository-url>
   cd lokalboost_ai
   ```

2. **Konfigurasi environment**
   ```bash
   cp .env.example .env
   ```
   
   Edit file `.env` dan isi dengan kredensial Anda:
   - `OPENAI_API_KEY`: API key dari OpenAI
   - `DB_USER`, `DB_PASS`, `DB_NAME`: Kredensial database

3. **Jalankan aplikasi dengan Docker**
   ```bash
   docker-compose up --build
   ```

4. **Akses aplikasi**
   - API Documentation: http://localhost:8000/docs
   - Health Check: http://localhost:8000/health
   - PostgreSQL: localhost:5432
   - Redis: localhost:6379

## 📝 Konfigurasi (`app/core/config.py`)

File `config.py` menggunakan **Pydantic Settings** untuk memuat konfigurasi dari `.env`:

```python
from app.core.config import settings

# Akses konfigurasi
print(settings.PROJECT_NAME)      # "LokalBoost AI"
print(settings.DATABASE_URL)      # postgresql://user:pass@host:port/dbname
print(settings.OPENAI_API_KEY)    # Your API key
```

### Variabel Konfigurasi

| Variabel | Tipe | Default | Deskripsi |
|----------|------|---------|-----------|
| `PROJECT_NAME` | str | "LokalBoost AI" | Nama proyek |
| `API_V1_STR` | str | "/api/v1" | Prefix API v1 |
| `DB_USER` | str | - | Username database |
| `DB_PASS` | str | - | Password database |
| `DB_NAME` | str | - | Nama database |
| `DB_HOST` | str | "db" | Host database |
| `DB_PORT` | int | 5432 | Port database |
| `DATABASE_URL` | str | (auto) | Connection string (auto-generated) |
| `REDIS_HOST` | str | "redis" | Host Redis |
| `REDIS_PORT` | int | 6379 | Port Redis |
| `OPENAI_API_KEY` | str | - | OpenAI API key |

## 🐳 Docker Services

- **api**: FastAPI application (port 8000)
- **db**: PostgreSQL database (port 5432)
- **redis**: Redis cache/broker (port 6379)
- **worker**: Celery worker untuk background tasks

## 🔧 Development

### Menjalankan Tests
```bash
# Coming soon
pytest
```

### Format Code
```bash
black app/
```

### Lint Code
```bash
flake8 app/
```

## 📚 API Documentation

Setelah aplikasi berjalan, akses dokumentasi interaktif di:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## 🎯 Roadmap MVP

- [ ] Week 1: Setup & API Integration (Google Business Profile)
- [ ] Week 2-3: Implementasi Review Responder Agent
- [ ] Week 4: Implementasi Content Creator Agent
- [ ] Week 5: Beta Testing & Iteration

## 📄 Lisensi

Copyright © 2025 LokalBoost AI. All rights reserved.

## 📧 Kontak

Untuk pertanyaan atau feedback, silakan buka issue di repository ini.

---

**Built with ❤️ for Indonesian UMKM**
