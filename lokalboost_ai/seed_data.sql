-- =====================================================
-- SEED DATA untuk Testing LokalBoost AI
-- =====================================================
-- File ini berisi data dummy UMKM untuk testing API
-- Jalankan: docker-compose exec db psql -U lokalboost_user -d lokalboost_db -f /app/seed_data.sql
-- =====================================================

-- Clear existing data (optional)
TRUNCATE TABLE review_replies CASCADE;
TRUNCATE TABLE reviews CASCADE;
TRUNCATE TABLE social_posts CASCADE;
TRUNCATE TABLE businesses CASCADE;

-- =====================================================
-- INSERT BUSINESSES (UMKM)
-- =====================================================

INSERT INTO businesses (id, name, business_type, location, contact_phone, contact_email, google_business_id, created_at, updated_at)
VALUES 
    (
        1,
        'Kopi Senja',
        'Kedai Kopi',
        'Bandung',
        '081234567890',
        'info@kopisenja.com',
        'ChIJabcdef123456', -- Mock Google Business Profile ID
        NOW(),
        NOW()
    ),
    (
        2,
        'Barbershop Klasik',
        'Barbershop',
        'Jakarta Selatan',
        '082345678901',
        'contact@barbershopklasik.id',
        'ChIJghijkl789012',
        NOW(),
        NOW()
    ),
    (
        3,
        'Salon Cantik Bunda',
        'Salon Kecantikan',
        'Surabaya',
        '083456789012',
        'saloncantikbunda@gmail.com',
        'ChIJmnopqr345678',
        NOW(),
        NOW()
    ),
    (
        4,
        'Bengkel Motor Jaya',
        'Bengkel Motor',
        'Bandung',
        '084567890123',
        'jaya.motor@gmail.com',
        'ChIJstuvwx901234',
        NOW(),
        NOW()
    ),
    (
        5,
        'Warung Makan Bu Tini',
        'Rumah Makan',
        'Yogyakarta',
        '085678901234',
        NULL, -- Tidak punya email
        'ChIJyzabcd567890',
        NOW(),
        NOW()
    );

-- =====================================================
-- INSERT REVIEWS (Ulasan Google Maps)
-- =====================================================

INSERT INTO reviews (id, business_id, reviewer_name, rating, review_text, sentiment, google_review_id, is_new, created_at)
VALUES 
    -- Reviews untuk Kopi Senja (Positif)
    (
        1,
        1,
        'Rizky Pratama',
        5,
        'Tempatnya cozy banget! Kopi susu andalannya enak pol. WiFi kenceng, cocok buat nugas atau meeting. Pelayanannya juga ramah. Bakal balik lagi pasti!',
        'Positif',
        'rev_kopi_001',
        false,
        NOW() - INTERVAL '2 days'
    ),
    (
        2,
        1,
        'Siti Nurhaliza',
        4,
        'Kopinya enak sih, tapi pas rame agak lama nunggu pesanan. Overall oke lah, tempatnya instagramable juga.',
        'Campuran',
        'rev_kopi_002',
        false,
        NOW() - INTERVAL '5 days'
    ),
    -- Reviews untuk Kopi Senja (Negatif)
    (
        3,
        1,
        'Budi Santoso',
        2,
        'Kemarin dateng jam 7 malam, ternyata es kopinya habis. Parah banget stok management-nya. Kecewa deh.',
        'Negatif',
        'rev_kopi_003',
        true,
        NOW() - INTERVAL '1 day'
    ),
    
    -- Reviews untuk Barbershop Klasik (Positif)
    (
        4,
        2,
        'Andi Wijaya',
        5,
        'Mantap jiwa! Tukang cukurnya skillful, hasil rapi banget. Harga 60rb udah include shampoo. Rekomended!',
        'Positif',
        'rev_barber_001',
        false,
        NOW() - INTERVAL '3 days'
    ),
    (
        5,
        2,
        'Dimas Prasetyo',
        5,
        'Langganan di sini sejak 2 tahun lalu. Gak pernah ngecewain. Orangnya ramah, tempatnya bersih, AC dingin. Top!',
        'Positif',
        'rev_barber_002',
        false,
        NOW() - INTERVAL '7 days'
    ),
    
    -- Reviews untuk Salon Cantik Bunda (Campuran)
    (
        6,
        3,
        'Maya Kusuma',
        3,
        'Hasilnya sih oke, tapi nunggu antriannya lama banget. Mending booking dulu kalo mau kesini. Capek nunggu hampir 2 jam.',
        'Campuran',
        'rev_salon_001',
        true,
        NOW() - INTERVAL '4 days'
    ),
    
    -- Reviews untuk Bengkel Motor Jaya (Negatif)
    (
        7,
        4,
        'Rudi Hartono',
        2,
        'Kemarin servis motor kok malah bunyi aneh setelah pulang. Udah balik lagi buat komplain. Kurang teliti kayaknya mekaniknya.',
        'Negatif',
        'rev_bengkel_001',
        true,
        NOW() - INTERVAL '1 day'
    ),
    
    -- Reviews untuk Warung Makan Bu Tini (Positif)
    (
        8,
        5,
        'Fajar Nugroho',
        5,
        'Makanan enak kayak masakan rumah! Porsi gede, harga murah meriah. Kalo ke Jogja wajib mampir sini. Ayam gorengnya juara!',
        'Positif',
        'rev_warung_001',
        false,
        NOW() - INTERVAL '3 days'
    );

-- =====================================================
-- INSERT REVIEW REPLIES (Draft balasan AI - Optional)
-- =====================================================

INSERT INTO review_replies (id, review_id, draft_text, keywords, is_approved, is_published, created_at, approved_at, published_at)
VALUES 
    (
        1,
        1, -- Review positif Kopi Senja
        'Halo Kak Rizky! Terima kasih banyak atas reviewnya yang sangat baik. Kami senang sekali Kakak menikmati Kopi Susu andalan kami dan suasana yang cozy. Tim kami selalu berusaha memberikan yang terbaik untuk pelanggan. Ditunggu kunjungan berikutnya ya! Salam hangat, Tim Kopi Senja ☕',
        'cozy, kopi susu, WiFi, pelayanan ramah',
        true,
        true,
        NOW() - INTERVAL '2 days',
        NOW() - INTERVAL '1 day',
        NOW() - INTERVAL '1 day'
    ),
    (
        2,
        3, -- Review negatif Kopi Senja
        'Halo Kak Budi, Terima kasih atas feedback jujurnya. Kami mohon maaf yang sebesar-besarnya atas ketidaknyamanan kemarin. Stok management kami memang sedang dalam perbaikan dan evaluasi. Masukan dari Kakak sangat berharga untuk kami. Sebagai bentuk permintaan maaf, kami ingin memberikan voucher diskon 30% untuk kunjungan berikutnya. Mohon hubungi kami di 081234567890. Terima kasih atas kesabarannya. Salam, Tim Kopi Senja',
        'stok habis, management, kecewa',
        false, -- Masih draft, belum disetujui
        false,
        NOW() - INTERVAL '1 day',
        NULL,
        NULL
    );

-- =====================================================
-- INSERT SOCIAL POSTS (Draft konten media sosial)
-- =====================================================

INSERT INTO social_posts (id, business_id, platform, caption, promo_detail, target_audience, tone, is_approved, is_published, created_at, approved_at, published_at)
VALUES 
    (
        1,
        1, -- Kopi Senja
        'instagram',
        'PROMO SPESIAL LONG WEEKEND! ☕🎉

Kopi Susu favorit kalian sekarang DISKON 30%! Cuma 3 hari aja dari Jumat-Minggu ini.

Yuk, ajak teman-teman kamu untuk ngopi bareng di Kopi Senja. WiFi kenceng, suasana cozy, dan yang pasti kopinya mantap!

📍 Jl. Dago No. 123, Bandung
⏰ Buka setiap hari 09.00-22.00

#KopiSenja #PromoKopi #KopiBandung #KulinerBandung #KopiSusu #DiskonKopi #LongWeekend #CafeBandung',
        'Diskon 30% Kopi Susu selama Long Weekend (Jumat-Minggu)',
        'Mahasiswa dan pekerja kantoran',
        'Antusias',
        false,
        false,
        NOW(),
        NULL,
        NULL
    ),
    (
        2,
        2, -- Barbershop Klasik
        'facebook',
        'GENTLEMAN, SAATNYA REFRESH TAMPILAN! 💈✂️

Special price bulan ini:
✅ Potong Rambut Premium - Rp 50.000 (biasa 70rb)
✅ Cukur Jenggot + Styling - FREE (khusus paket potong)
✅ Konsultasi gaya rambut GRATIS

Booking sekarang via WhatsApp: 082345678901
Atau langsung datang ke:
📍 Jl. Fatmawati No. 45, Jakarta Selatan

Jangan sampai kehabisan slot! Limited hanya untuk 50 orang pertama.

#BarbershopKlasik #BarberJakarta #PotongRambut #GroomingPria #BarbershopJaksel #MensHaircut',
        'Promo potong rambut premium Rp 50.000, cukur jenggot gratis',
        'Pria usia 20-40 tahun',
        'Profesional',
        false,
        false,
        NOW(),
        NULL,
        NULL
    ),
    (
        3,
        5, -- Warung Makan Bu Tini
        'instagram',
        'KANGEN MASAKAN RUMAH? 🍛😋

Di Warung Makan Bu Tini, semua masakan dibuat dengan cinta layaknya masakan rumah sendiri!

Menu Andalan Hari Ini:
🍗 Ayam Goreng Kremes - 15K
🐟 Pecel Lele Sambel Mentah - 12K  
🍜 Soto Ayam Kuah Bening - 10K
🍚 + Nasi putih sepuasnya!

Porsi mantap, harga ramah kantong mahasiswa. Makan siang bareng yuk!

📍 Jl. Kaliurang KM 5, Yogyakarta
⏰ Buka Senin-Sabtu, 10.00-20.00

Tag temen yang doyan makan! 😄

#WarungBuTini #KulinerJogja #MakanEnak #MasakanRumah #AyamGoreng #MahasiswaJogja #MurahMeriah #WarungNasi',
        NULL,
        'Mahasiswa dan keluarga',
        'Ramah',
        false,
        false,
        NOW(),
        NULL,
        NULL
    );

-- =====================================================
-- RESET SEQUENCE (ID Auto-increment)
-- =====================================================

SELECT setval('businesses_id_seq', (SELECT MAX(id) FROM businesses));
SELECT setval('reviews_id_seq', (SELECT MAX(id) FROM reviews));
SELECT setval('review_replies_id_seq', (SELECT MAX(id) FROM review_replies));
SELECT setval('social_posts_id_seq', (SELECT MAX(id) FROM social_posts));

-- =====================================================
-- VERIFICATION QUERIES
-- =====================================================

-- Tampilkan summary data yang sudah diinsert
SELECT 'BUSINESSES' as table_name, COUNT(*) as total_records FROM businesses
UNION ALL
SELECT 'REVIEWS', COUNT(*) FROM reviews
UNION ALL
SELECT 'REVIEW_REPLIES', COUNT(*) FROM review_replies
UNION ALL
SELECT 'SOCIAL_POSTS', COUNT(*) FROM social_posts;

-- =====================================================
-- DONE! Data seed berhasil.
-- =====================================================
