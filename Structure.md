Struktur Direktori Proyek: lokalboost_ai (✅ SUDAH DIIMPLEMENTASI)

Struktur ini memisahkan konfigurasi, endpoint API, logika bisnis (agents), database (models), dan worker tasks. Proyek ini mendukung multi-provider AI (OpenAI, Groq, Ollama, Mock) dengan deployment terpisah untuk testing.

Plaintext

lokalboost_ai/                   # Variant utama (development)
├── .vscode/                     # Pengaturan spesifik VSCode
│   ├── extensions.json          # ✅ Rekomendasi ekstensi
│   └── settings.json            # ✅ Python linting & formatting
├── .docker/                     # Konfigurasi Docker
│   ├── Dockerfile               # ✅ Python 3.11 slim image
│   └── .dockerignore
├── .env                         # ✅ Kredensial rahasia (API Keys, DB Pass)
├── .gitignore                   # ✅ Ignore env, __pycache__, dll
├── docker-compose.yml           # ✅ 4 services (API, DB, Redis, Worker)
├── requirements.txt             # ✅ Python dependencies (FastAPI, OpenAI, Celery)
├── README.md                    # ✅ Dokumentasi proyek
├── SETUP_AI_PROVIDERS.md        # ✅ Panduan setup Ollama, Groq, OpenAI
│
└── app/                         # ✅ INTI aplikasi
    ├── __init__.py
    ├── main.py                  # ✅ Entry point FastAPI (health check, docs)
    │
    ├── api/                     # ✅ Endpoint API (Routers)
    │   ├── __init__.py
    │   ├── api_v1.py            # ✅ Menggabungkan semua router V1
    │   └── endpoints/
    │       ├── __init__.py
    │       ├── ai_config.py     # ✅ Endpoint untuk cek AI provider status
    │       ├── content_agent.py # ✅ POST /api/v1/content/generate
    │       └── review_agent.py  # ✅ POST /api/v1/reviews/generate
    │
    ├── agents/                  # ✅ OTAK AI (Logic & Prompts)
    │   ├── __init__.py
    │   ├── agent_content_creator.py     # ✅ Social media content generation
    │   ├── agent_review_responder.py    # ✅ Review sentiment analysis + reply
    │   ├── alternative_ai.py            # ✅ Mock AI provider (testing)
    │   ├── ollama_provider.py           # ✅ Local open source AI (Llama, Qwen)
    │   ├── groq_provider.py             # ✅ Groq API (free 6K/day)
    │   └── prompts/                     # ✅ System prompts dalam Bahasa Indonesia
    │       ├── content_creator.prompt   # ✅ Prompt untuk social media
    │       └── review_responder.prompt  # ✅ Prompt untuk balasan ulasan
    │
    ├── core/                    # ✅ Konfigurasi dan file inti
    │   ├── __init__.py
    │   └── config.py            # ✅ Pydantic Settings (baca .env)
    │
    ├── db/                      # ✅ Database Models (SQLAlchemy)
    │   ├── __init__.py
    │   ├── base.py              # ✅ Base class untuk semua models
    │   ├── session.py           # ✅ Database session management
    │   └── models/
    │       ├── __init__.py
    │       ├── business.py      # ✅ Model Business (UMKM data)
    │       ├── review.py        # ✅ Model Review, ReviewReply
    │       └── social_post.py   # ✅ Model SocialPost (content drafts)
    │
    ├── schemas/                 # ✅ Pydantic Validation Schemas
    │   ├── __init__.py
    │   ├── content.py           # ✅ ContentInput, ContentOutput
    │   └── review.py            # ✅ ReviewInput, ReviewOutput
    │
    ├── services/                # ⚠️ Belum diimplementasi (future)
    │   ├── __init__.py
    │   ├── google_api_client.py # 🔜 Google Business Profile API integration
    │   └── web_scraper.py       # 🔜 Scraper untuk event lokal
    │
    └── worker/                  # ✅ Background Tasks (Celery)
        ├── __init__.py
        ├── celery_app.py        # ✅ Celery configuration dengan Redis broker
        └── tasks/
            ├── __init__.py
            ├── content_tasks.py # ✅ Async content generation
            └── review_tasks.py  # ✅ Async review monitoring & reply

---

## 🗂️ Multi-Variant Structure (3 Deployment Options)

```
D:\Project\Unicorn\
├── lokalboost_ollama/    # ✅ Ollama variant (Port 8000)
├── lokalboost_groq/      # ✅ Groq variant (Port 8001)  
├── lokalboost_openai/    # ✅ OpenAI variant (Port 8002)
└── MULTI_VARIANT_SETUP.md # ✅ Dokumentasi setup semua variant
```

Setiap variant memiliki struktur identik, hanya berbeda di konfigurasi `.env` dan ports di `docker-compose.yml`.
Isi File Kunci untuk Memulai di VSCode
Berikut adalah konten awal yang dapat Anda salin-tempel langsung ke VSCode Anda.

1. .vscode/settings.json
Ini akan secara otomatis mengkonfigurasi VSCode Anda untuk linting (mencari error) dan formatting (merapikan kode) saat Anda menyimpan file.

JSON

{
  "python.pythonPath": "venv/bin/python",
  "python.analysis.autoSearchPaths": false,
  "python.linting.enabled": true,
  "python.linting.flake8Enabled": true,
  "python.linting.pylintEnabled": false,
  "python.formatting.provider": "black",
  "editor.formatOnSave": true,
  "editor.codeActionsOnSave": {
    "source.organizeImports": true
  }
}
2. .vscode/extensions.json
Ini akan menyarankan ekstensi yang wajib di-install kepada siapa saja yang membuka proyek ini di VSCode.

JSON

{
  "recommendations": [
    "ms-python.python",         // Dukungan Python
    "ms-python.vscode-docker",  // Dukungan Docker
    "eamodio.gitlens",          // Fitur Git yang canggih
    "njpwerner.autodocstring"   // Membantu membuat dokumentasi kode
  ]
}
3. requirements.txt
Daftar library Python yang Anda perlukan untuk MVP.

Plaintext

# --- Core Framework ---
fastapi
uvicorn[standard]

# --- AI & LLMs ---
openai
langchain
langchain-openai

# --- Database ---
sqlalchemy
psycopg2-binary        # Driver untuk PostgreSQL
alembic                # Untuk migrasi database

# --- Background Tasks ---
celery
redis

# --- Utilities ---
pydantic
pydantic-settings      # Untuk membaca .env
python-dotenv
httpx                  # Untuk memanggil API eksternal
4. .docker/Dockerfile
Instruksi untuk membangun image aplikasi Anda.

Dockerfile

# Gunakan base image Python 3.11
FROM python:3.11-slim

# Tetapkan direktori kerja
WORKDIR /app

# Atur environment variable
ENV PYTHONDONTWRITEBYTECODE 1
ENV PYTHONUNBUFFERED 1

# Install dependensi sistem jika perlu (misal: untuk PostgreSQL)
# RUN apt-get update && apt-get install -y ...

# Install dependensi Python
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Salin kode aplikasi Anda
COPY ./app /app/app

# (Command akan dieksekusi oleh docker-compose)
5. docker-compose.yml
Ini adalah "jantung" dari setup Anda. Satu perintah (docker-compose up) akan menyalakan API Anda, Databasenya, Cache-nya, dan Worker-nya.

YAML

version: '3.8'

services:
  # 1. Layanan API (FastAPI)
  api:
    build:
      context: .
      dockerfile: .docker/Dockerfile
    container_name: lokalboost_api
    env_file: .env
    volumes:
      - ./app:/app/app # Sinkronkan kode Anda di /app
    ports:
      - "8000:8000"     # Map port 8000
    depends_on:
      - db
      - redis
    command: ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]

  # 2. Database (PostgreSQL)
  db:
    image: postgres:15
    container_name: lokalboost_db
    environment:
      - POSTGRES_USER=${DB_USER}
      - POSTGRES_PASSWORD=${DB_PASS}
      - POSTGRES_DB=${DB_NAME}
    ports:
      - "5432:5432"
    volumes:
      - postgres_data:/var/lib/postgresql/data

  # 3. Cache / Message Broker (Redis)
  redis:
    image: redis:7
    container_name: lokalboost_redis
    ports:
      - "6379:6379"

  # 4. Background Worker (Celery)
  worker:
    build:
      context: .
      dockerfile: .docker/Dockerfile
    container_name: lokalboost_worker
    env_file: .env
    volumes:
      - ./app:/app/app
    depends_on:
      - api
      - redis
    command: ["celery", "-A", "app.worker.celery_app", "worker", "--loglevel=info"]

volumes:
  postgres_data:
Langkah Selanjutnya di VSCode
Buat Proyek: Buat folder lokalboost_ai, lalu buat semua file dan folder di atas.

Salin Konten: Salin-tempel konten starter yang saya berikan.

Buat .env: Buat file .env di root dan isi kredensial DB_USER, DB_PASS, DB_NAME, dan OPENAI_API_KEY Anda.

Install Ekstensi: Buka proyek di VSCode. VSCode akan otomatis mendeteksi .vscode/extensions.json dan menyarankan Anda menginstal ekstensi tersebut.

Jalankan Docker: Buka Terminal di VSCode (Ctrl+) dan jalankan docker-compose up --build`.

Jika semua berjalan lancar, Anda akan melihat semua 4 container (api, db, redis, worker) berjalan. Anda bisa membuka http://localhost:8000/docs di browser Anda untuk melihat dokumentasi API FastAPI Anda (yang masih kosong).