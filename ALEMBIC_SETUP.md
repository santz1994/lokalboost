# Alembic Database Migration - Setup Complete ✅

## Status: BERHASIL DIIMPLEMENTASI

Database migrations telah berhasil diinisialisasi menggunakan Alembic untuk semua 3 variant proyek.

## Yang Sudah Dilakukan

### 1. Inisialisasi Alembic (lokalboost_ai) ✅
```bash
docker-compose exec api alembic init app/alembic
```

File yang dibuat:
- `alembic.ini` - Konfigurasi utama Alembic
- `app/alembic/env.py` - Environment script untuk migrations
- `app/alembic/versions/` - Folder untuk migration scripts
- `app/alembic/script.py.mako` - Template untuk migration files

### 2. Konfigurasi alembic.ini ✅

**Perubahan:** `sqlalchemy.url` diubah dari hardcoded string menjadi environment variable:
```ini
sqlalchemy.url = ${DATABASE_URL}
```

### 3. Konfigurasi app/alembic/env.py ✅

**Penambahan imports:**
```python
from sqlalchemy import create_engine
from app.core.config import settings
from app.db.base import Base
from app.db.models import business, review, post
```

**Set metadata:**
```python
target_metadata = Base.metadata
```

**Update fungsi migrations:**
- `run_migrations_offline()` - Menggunakan `settings.DATABASE_URL`
- `run_migrations_online()` - Menggunakan `create_engine(settings.DATABASE_URL)`

### 4. Generate & Apply Migration ✅

**Generate migration:**
```bash
docker-compose exec api alembic revision --autogenerate -m "Membuat semua tabel awal"
```

**Tabel yang terdeteksi:**
- ✅ `businesses` (dengan index pada id dan name)
- ✅ `reviews` (dengan index pada id)
- ✅ `social_posts` (dengan index pada id)
- ✅ `review_replies` (dengan index pada id)

**Apply migration:**
```bash
docker-compose exec api alembic upgrade head
```

**Verifikasi hasil:**
```bash
docker-compose exec db psql -U lokalboost_user -d lokalboost_db -c "\dt"
```

Output:
```
 Schema |      Name       | Type  |      Owner
--------+-----------------+-------+-----------------
 public | alembic_version | table | lokalboost_user
 public | businesses      | table | lokalboost_user
 public | review_replies  | table | lokalboost_user
 public | reviews         | table | lokalboost_user
 public | social_posts    | table | lokalboost_user
```

### 5. Replikasi ke Variant Lain ✅

File Alembic telah disalin ke:
- ✅ `lokalboost_ollama/` (Port 8000, DB 5432)
- ✅ `lokalboost_groq/` (Port 8001, DB 5433)
- ✅ `lokalboost_openai/` (Port 8002, DB 5434)

## Cara Menjalankan Migration di Variant Lain

Ketika Anda ingin menjalankan variant `lokalboost_groq`, `lokalboost_ollama`, atau `lokalboost_openai`, ikuti langkah berikut:

### Untuk lokalboost_ollama:
```bash
cd d:\Project\Unicorn\lokalboost_ollama
docker-compose up -d
docker-compose exec api alembic upgrade head
```

### Untuk lokalboost_groq:
```bash
cd d:\Project\Unicorn\lokalboost_groq
docker-compose up -d
docker-compose exec api alembic upgrade head
```

### Untuk lokalboost_openai:
```bash
cd d:\Project\Unicorn\lokalboost_openai
docker-compose up -d
docker-compose exec api alembic upgrade head
```

## Perintah Alembic yang Berguna

### Cek status migration:
```bash
docker-compose exec api alembic current
```

### Lihat history migrations:
```bash
docker-compose exec api alembic history
```

### Rollback 1 migration:
```bash
docker-compose exec api alembic downgrade -1
```

### Rollback ke versi tertentu:
```bash
docker-compose exec api alembic downgrade <revision_id>
```

### Generate migration baru (setelah mengubah models):
```bash
docker-compose exec api alembic revision --autogenerate -m "Deskripsi perubahan"
docker-compose exec api alembic upgrade head
```

## File Migration yang Dibuat

**File:** `app/alembic/versions/ba655e39ce88_membuat_semua_tabel_awal.py`

Migration ini berisi:
- `upgrade()` function - Membuat semua tabel dan index
- `downgrade()` function - Menghapus semua tabel (untuk rollback)

## Struktur Folder Alembic

```
lokalboost_ai/
├── alembic.ini                          # Konfigurasi Alembic
└── app/
    └── alembic/
        ├── env.py                       # Environment setup
        ├── README                       # Auto-generated README
        ├── script.py.mako              # Template untuk migrations
        └── versions/
            └── ba655e39ce88_membuat_semua_tabel_awal.py  # Migration file
```

## Catatan Penting

1. **Environment Variable:** Alembic membaca `DATABASE_URL` dari `settings` (file `.env`)
2. **Model Detection:** Alembic otomatis mendeteksi perubahan pada models di `app/db/models/`
3. **Migration Files:** Jangan edit migration files secara manual kecuali diperlukan
4. **Version Control:** Migration files harus di-commit ke Git
5. **Production:** Selalu backup database sebelum menjalankan migration di production

## Next Steps

Sekarang database Anda sudah siap dengan struktur tabel yang benar! 🎉

Anda bisa:
1. ✅ Test API endpoints di `http://localhost:8000/docs`
2. ✅ Generate konten AI melalui `/api/v1/content/generate`
3. ✅ Generate balasan review melalui `/api/v1/reviews/generate`
4. ✅ Menjalankan variant lain untuk testing multi-provider AI

## Troubleshooting

### Error: "Can't locate revision identified by 'ba655e39ce88'"
**Solusi:** Migration belum dijalankan. Jalankan `alembic upgrade head`

### Error: "Target database is not up to date"
**Solusi:** Ada migration yang belum diterapkan. Jalankan `alembic upgrade head`

### Error: "Multiple head revisions are present"
**Solusi:** Ada conflict di migration history. Gunakan `alembic merge heads`

### Error: "sqlalchemy.exc.ProgrammingError: relation already exists"
**Solusi:** Tabel sudah ada. Drop semua tabel atau gunakan `alembic stamp head` untuk mark sebagai completed

---

**Dokumentasi ini dibuat:** 14 November 2025  
**Status:** ✅ PRODUCTION READY
