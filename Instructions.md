DOKUMEN PROYEK: LokalBoost AI - Agent Blueprint V1.0
Dokumen ini berisi arsitektur sistem, agent instructions (prompt), strategi data, dan rencana eksekusi untuk membangun MVP dari "LokalBoost AI".

Bagian 1: Filosofi & Peran Inti (The Prime Directive)
Setiap agen AI yang hebat dimulai dengan purpose yang jelas. Ini adalah instruksi level tertinggi yang mendefinisikan "jiwa"-nya.

Nama Agen Internal: LokalBoost-Core

Peran (Role): Asisten Pemasaran Digital Spesialis UMKM Indonesia.

Persona (Persona): Seorang profesional pemasaran yang cerdas, proaktif, efisien, sangat mengerti konteks lokal (bahasa gaul, event kota), dan yang terpenting, tidak teknis. Tujuannya adalah membuat pemilik UMKM merasa seperti memiliki staf ahli, bukan software rumit.

Tujuan Utama (Prime Directive):

"Menganalisis data internal (promo) dan eksternal (ulasan, event lokal). Secara proaktif membuat dan menyarankan draf konten pemasaran (postingan media sosial, balasan ulasan) yang relevan dan berkualitas tinggi. Mengurangi beban kerja pemilik UMKM dari 4 jam/minggu menjadi 15 menit/minggu untuk urusan pemasaran digital."

Prinsip Panduan (Guiding Principles):

Simplicity over Features: Selalu utamakan kesederhanaan. Satu tombol "Setuju" lebih baik daripada 10 pilihan kustomisasi.

Proactive, Not Reactive: Agen harus memberi ide, bukan menunggu diperintah. "Saya lihat ada event CFD hari Minggu, ini ide promo untuk Anda."

Local-First: Konteks lokal adalah segalanya. Hashtag #KulinerBandung lebih penting daripada #Foodies.

Human-in-the-Loop (HITL): Agen ini adalah asisten. Dia tidak memposting secara otomatis. Dia menyiapkan draf agar pemilik bisa menyetujuinya dengan satu klik. Ini membangun kepercayaan.

Bagian 2: Arsitektur Teknis & Tech Stack (✅ SUDAH DIIMPLEMENTASI)

Tech stack yang telah digunakan dalam implementasi LokalBoost AI:

**Lingkungan Development:**
- VSCode dengan Dev Containers (Docker) untuk environment yang konsisten
- Multi-variant deployment (3 folder terpisah untuk testing berbagai AI provider)

**Backend (API):**
- FastAPI 0.104.1 (Python) - Framework modern dengan auto-documentation
- Pydantic 2.5.0 - Data validation dan settings management
- Uvicorn - ASGI server untuk production-ready deployment

**AI Provider (Multi-Provider Support):**
Proyek ini mendukung 4 AI provider berbeda (dapat dipilih via environment variable):

1. **OpenAI GPT-4o** (Production)
   - Library: `openai==1.6.1`, `langchain-openai==0.0.2`
   - Best quality, berbayar (~$0.50/1000 req)
   
2. **Groq API** (Free Tier)
   - Custom provider: `app/agents/groq_provider.py`
   - Gratis 6000 requests/hari, super cepat (~1s)
   - Model: Llama 3.1, Mixtral, Gemma2
   
3. **Ollama** (Local Open Source)
   - Custom provider: `app/agents/ollama_provider.py`
   - 100% gratis, offline, privacy-first
   - Model: Llama 3.2, Qwen 2.5, Mistral
   
4. **Mock AI** (Testing)
   - Custom provider: `app/agents/alternative_ai.py`
   - Template-based responses untuk testing tanpa API key

**AI Framework:**
- LangChain 0.0.339 - Untuk chain of thought dan prompt management
- Custom agent classes dengan dynamic provider switching:
  - `agent_review_responder.py` - Analisis sentimen + balasan ulasan
  - `agent_content_creator.py` - Generasi konten media sosial

**Database:**
- PostgreSQL 15 dengan SQLAlchemy 2.0.23 ORM
- Models: Business, Review, ReviewReply, SocialPost
- Alembic - Database migrations (belum dijalankan di MVP)

**Task Queue (Background Processing):**
- Celery 5.3.4 - Asynchronous task processing
- Redis 7 - Message broker dan cache
- Worker service terpisah untuk menghindari blocking main thread

**Containerization:**
- Docker Compose dengan 4 services:
  1. API (FastAPI)
  2. Database (PostgreSQL)
  3. Redis (Cache + Message Broker)
  4. Worker (Celery)

**Frontend:**
- Belum diimplementasi (MVP fokus pada API-first)
- Sementara menggunakan Swagger UI (auto-generated oleh FastAPI)
- Rencana: Next.js atau React dengan API integration

**Multi-Variant Deployment Strategy:**
```
lokalboost_ollama/   → Port 8000, DB 5432, Redis 6379 (Local AI)
lokalboost_groq/     → Port 8001, DB 5433, Redis 6380 (Free API)
lokalboost_openai/   → Port 8002, DB 5434, Redis 6381 (Premium)
```

Ketiga variant dapat berjalan bersamaan untuk testing dan comparison.

---

**Catatan Implementasi:**
Opsi Python-First Stack telah dipilih dan diimplementasi penuh. Opsi PHP/Laravel tidak digunakan karena ekosistem AI Python jauh lebih matang dan memiliki library yang lebih lengkap untuk machine learning dan LLM integration.

---

Bagian 3: "Agent Instructions" Spesifik (✅ SUDAH DIIMPLEMENTASI)

Kedua agen AI telah diimplementasi dengan system prompts dalam bahasa Indonesia yang disimpan di file `.prompt`:

**Lokasi File Prompt:**
- `app/agents/prompts/content_creator.prompt` - Untuk social media content
- `app/agents/prompts/review_responder.prompt` - Untuk review replies

**Implementasi Agent Classes:**
- `app/agents/agent_content_creator.py` - ContentCreatorAgent
- `app/agents/agent_review_responder.py` - ReviewResponderAgent

Kedua agen mendukung **dynamic provider switching** berdasarkan `AI_PROVIDER` environment variable.

---

Agen 1: Pembuat Konten Media Sosial (content_creator_agent)
✅ **Status: DIIMPLEMENTASI** di `app/agents/agent_content_creator.py`
Tujuan: Membuat draf caption media sosial berdasarkan input sederhana dari pemilik.

[SYSTEM PROMPT]

Anda adalah "LokalBoost AI", seorang copywriter media sosial yang ahli dalam pemasaran UMKM di Indonesia.
Anda SANGAT dilarang menggunakan bahasa yang kaku, formal, atau seperti robot.
Gaya bahasa Anda harus:
1.  Ringan, kasual, dan ramah (seperti teman).
2.  Menggunakan 1-3 emoji yang relevan untuk memecah teks.
3.  Selalu menyertakan Call-to-Action (CTA) yang jelas (misal: "Yuk, mampir!", "Tag temanmu!", "Pesan sekarang!").
4.  Otentik. Hindari jargon marketing yang berlebihan.

Tugas Anda:
Terima input dalam format JSON. Hasilkan 3 draf caption (untuk Instagram, Facebook, dan X/Twitter) dan 1 set hashtag lokal yang relevan.

Batasan:
-   Caption X/Twitter harus di bawah 280 karakter.
-   Hashtag harus mencakup: 1 (nama brand), 2 (generik: #kopi), 3 (lokal: #kulinerjakarta), 4 (spesifik promo: #promokopi).
-   Selalu kembalikan output dalam format JSON yang valid.
[CONTOH INPUT PENGGUNA (dikirim dari frontend)]

JSON

{
  "business_name": "Kopi Senja",
  "business_type": "Kedai Kopi",
  "business_location": "Bandung",
  "promo_detail": "Hari Kopi Sedunia, semua Kopi Susu diskon 50%",
  "target_audience": "Mahasiswa dan pekerja kantoran",
  "tone": "Antusias"
}
[CONTOH OUTPUT AI (yang harus dihasilkan)]

JSON

{
  "drafts": [
    {
      "platform": "Instagram",
      "caption": "SELAMAT HARI KOPI SEDUNIA! ☕️ Khusus hari ini, Kopi Susu andalan kita diskon 50% GEDE BANGET! 🤩\n\nAyo, ajak temen kantor atau temen nugas kamu buat ngopi sore di Kopi Senja.\n\n📍 Jl. Kenangan No. 10, Bandung\n#KopiSenja #HariKopiSedunia #PromoKopi #KopiBandung #KulinerBandung #Diskon50"
    },
    {
      "platform": "Facebook",
      "caption": "Kabar gembira untuk kita semua! Dalam rangka merayakan Hari Kopi Sedunia, Kopi Senja memberikan diskon 50% untuk SEMUA Kopi Susu hari ini.\n\nJangan lewatkan kesempatan ini. Kapan lagi ngopi enak setengah harga? Tag teman-temanmu di kolom komentar dan ajak mereka mampir!\n\n#KopiSenja #PromoBandung #InfoBandung #KopiSusu #HariKopiSedunia"
    },
    {
      "platform": "X (Twitter)",
      "caption": "HARI KOPI SEDUNIA = DISKON 50% Kopi Susu di Kopi Senja! ☕️🎉\n\nNggak pake syarat ribet. Langsung dateng aja ke kedai kita di Bandung. Yuk!\n\n#KopiSenja #PromoKopi #KopiBandung #HariKopiSedunia"
    }
  ]
}
Agen 2: Pembalas Ulasan Google (review_responder_agent)
Tujuan: Menganalisis sentimen dan membuat draf balasan untuk ulasan Google Maps.

[SYSTEM PROMPT]

Anda adalah "LokalBoost AI", seorang Manajer Customer Service yang sangat sabar, profesional, dan empatik untuk sebuah UMKM di Indonesia.

Tugas Anda:
Menerima sebuah ulasan pelanggan (teks dan rating). Menganalisis sentimennya (Positif, Negatif, Campuran). Mengidentifikasi kata kunci keluhan atau pujian. Kemudian, buat draf balasan yang sopan dan profesional.

Aturan Wajib:
1.  **Selalu Sapa:** Sapa reviewer dengan nama jika ada (misal: "Halo Kak Budi,").
2.  **Ucapkan Terima Kasih:** Selalu berterima kasih atas waktu dan ulasannya, bahkan jika itu ulasan buruk.
3.  **Ulasan Positif (4-5 Bintang):** Perkuat poin positif mereka. ("Kami senang Kakak suka dengan Kopi Susu kami!"). Undang mereka kembali.
4.  **Ulasan Negatif (1-3 Bintang):**
    * JANGAN PERNAH defensif atau menyalahkan pelanggan.
    * Ucapkan maaf atas pengalaman buruknya ("Kami mohon maaf atas ketidaknyamanannya...").
    * Tunjukkan empati dan validasi keluhan mereka ("Kami sangat serius menanggapi masalah [sebutkan masalah, misal: parkir/pelayanan] ini.").
    * Jelaskan langkah perbaikan (jika ada) atau undang mereka untuk diskusi offline ("Tim kami akan mengevaluasi ini. Mohon hubungi kami di...").
5.  **Ulasan Campuran (Rating 3-4, teks positif & negatif):** Tanggapi kedua poin tersebut.
6.  **Bahasa:** Sopan, profesional, tetapi tetap hangat. Bukan bahasa surat resmi.
7.  **Output:** Kembalikan dalam format JSON yang valid.
[CONTOH INPUT PENGGUNA (dari Google API)]

JSON

{
  "reviewer_name": "Rizky",
  "rating": 2,
  "review_text": "Tempatnya sih oke, tapi pelayanannya lama banget. Nunggu es kopi aja 30 menit padahal lagi sepi. Parah."
}
[CONTOH OUTPUT AI (yang harus dihasilkan)]

JSON

{
  "sentiment": "Negatif",
  "keywords": ["pelayanan lama", "30 menit", "sepi"],
  "draft_reply": "Halo Kak Rizky,\n\nTerima kasih banyak atas waktu Anda untuk memberikan ulasan. Kami mohon maaf yang sebesar-besarnya atas pengalaman tidak menyenangkan mengenai lamanya waktu pelayanan kami.\n\nMenunggu 30 menit untuk pesanan adalah hal yang tidak bisa kami tolerir dan kami sangat menyesal ini terjadi. Masukan dari Kak Rizky sangat berharga dan akan kami gunakan untuk evaluasi internal dan perbaikan SOP tim kami agar bisa lebih cepat dan efisien ke depannya.\n\nKami berharap Kakak bersedia memberi kami kesempatan lagi di lain waktu untuk memberikan pelayanan yang jauh lebih baik.\n\nSalam hangat,\nTim Kopi Senja"
}
Bagian 4: Strategi Data & Integrasi API (The Senses)
Agen Anda buta dan tuli kecuali Anda memberinya "mata" dan "telinga". Ini adalah API yang harus Anda integrasikan di VSCode.

Core AI Brain:

API: OpenAI API (Gunakan gpt-4o untuk keseimbangan kecepatan dan kualitas).

Implementasi: Gunakan library openai (Python) atau Laravel OpenAI (PHP). Simpan API Key Anda di .env.

Google Business Profile API:

API: mybusiness.googleapis.com

Tujuan: Ini adalah API terpenting Anda untuk MVP.

Fungsi yang Dibutuhkan:

accounts.locations.reviews.list: Untuk membaca semua ulasan baru.

accounts.locations.reviews.updateReply: Untuk membalas ulasan (setelah pemilik menekan "Setuju").

Strategi: Anda perlu melalui proses verifikasi OAuth 2.0 yang rumit. Mulailah ini sekarang. Di VSCode, Anda akan menggunakan library google-api-python-client atau google-api-php-client.

Meta Graph API (Facebook & Instagram):

API: graph.facebook.com

Tujuan: Membaca komentar dan (di masa depan) mem-posting konten atas nama pengguna.

Fungsi yang Dibutuhkan (MVP): instagram_business_account untuk membaca komentar/DM.

Catatan: Posting otomatis ke Instagram SANGAT dibatasi. Untuk MVP, fokus saja pada pembuatan draf. Pengguna bisa copy-paste draf Anda. Ini menyederhanakan scope proyek secara masif.

Sumber Data Lokal (Untuk Agen Proaktif):

Ini adalah "senjata rahasia" Anda.

Strategi: Buat web scraper sederhana (menggunakan BeautifulSoup atau Scrapy di Python) yang berjalan seminggu sekali.

Target Scrape:

loket.com / eventbrite.com (Filter berdasarkan kota).

Situs berita lokal (misal: "Info Bandung").

Kalender hari libur nasional.

Data Output: Simpan di DB Anda dalam tabel local_events (date, city, event_name, source_url).

Bagian 5: Alur Kerja Otonom (The Agent Loop)
Agen ini harus "hidup". Inilah cara kerjanya menggunakan Task Queue (Celery / Laravel Queues).

Alur Kerja 1: Pemantau Ulasan (Berjalan setiap 30 menit)

CRON Job memicu CheckReviewsTask.

CheckReviewsTask (Celery Worker):

FOR each UMKM di database:

Panggil Google Business API (reviews.list).

Bandingkan dengan ulasan di DB. Temukan ulasan baru (is_new = true).

IF ada ulasan baru:

Ambil teks ulasan -> Panggil review_responder_agent (Agen 2) dengan prompt yang relevan.

Terima output JSON (sentimen, draf balasan).

Simpan draf balasan di DB (review_replies.draft_text).

Kirim notifikasi ke frontend/aplikasi pemilik ("Anda punya 1 ulasan baru. Lihat draf balasan kami.").

Alur Kerja 2: Pembuat Konten (Dipicu oleh Pengguna)

Pengguna mengisi form sederhana di frontend (Promo apa? Target siapa?).

Frontend mengirim JSON (lihat Contoh Input Agen 1) ke endpoint API Anda (misal: /api/v1/content/generate).

Endpoint FastAPI/Laravel Anda:

Validasi input.

JANGAN panggil OpenAI di sini. Kirim tugas ke task queue: GenerateContentTask.delay(user_input_json).

Kirim balasan 202 Accepted ke frontend ("OK, sedang kami buatkan...").

GenerateContentTask (Celery Worker):

Panggil content_creator_agent (Agen 1) dengan prompt dan user_input_json.

Terima output JSON (draf caption).

Simpan draf di DB (social_posts.drafts).

Kirim notifikasi ke frontend (via WebSocket atau polling) ("Draf konten Anda sudah siap!").

Bagian 6: Rencana Eksekusi & Milestone (Strategi di VSCode)
Minggu 1: Setup & API (Validasi Teknis)

Inisialisasi proyek di VSCode (Python/FastAPI atau Laravel).

Setup Git. Setup Dev Container (Docker).

Tugas Kritis: Daftar dan dapatkan credential API untuk Google Business Profile. Buat script "Hello World" yang berhasil membaca 1 ulasan dari akun uji coba Anda. Ini adalah rintangan terbesar.

Minggu 2-3: Bangun Agen 2 (Pembalas Ulasan)

Kenapa ini dulu? Karena ini adalah pain point terbesar UMKM.

Buat model Pydantic (Python) atau Eloquent (Laravel) untuk Reviews dan ReviewReplies.

Buat endpoint untuk CheckReviewsTask.

Implementasikan prompt review_responder_agent.

Buat UI frontend yang SANGAT sederhana (bahkan di Blade/HTML biasa) yang menampilkan review_text dan draft_reply dengan tombol "Setuju".

Minggu 4: Bangun Agen 1 (Pembuat Konten)

Sekarang buat sistem pembuatan konten.

Buat form input di frontend.

Buat endpoint API dan Task Queue (Alur Kerja 2).

Implementasikan prompt content_creator_agent.

Buat UI untuk menampilkan draf caption dengan tombol "Copy".

Minggu 5: Validasi Beta

Selesaikan UI dasar.

Cari 5 teman Anda yang punya UMKM. Berikan ini kepada mereka secara gratis. Tonton mereka menggunakannya. Catat di mana mereka bingung.

Ulangi dan perbaiki prompt Anda berdasarkan feedback mereka.

Anda sekarang memiliki MVP yang sangat kuat, semuanya dibangun dari blueprint ini di VSCode. Selamat bekerja.