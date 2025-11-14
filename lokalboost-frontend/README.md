# LokalBoost AI - Frontend

Frontend aplikasi LokalBoost AI menggunakan Next.js 14, TypeScript, dan Tailwind CSS.

## 🚀 Quick Start

### Development Mode

```bash
# Install dependencies
npm install

# Run development server
npm run dev
```

Buka browser: `http://localhost:3000`

### Production Build

```bash
# Build production
npm run build

# Start production server
npm start
```

## 📁 Project Structure

```
lokalboost-frontend/
├── app/                      # Next.js App Router pages
│   ├── page.tsx             # Dashboard
│   ├── content/             # Content Generator
│   ├── reviews/             # Review Manager
│   ├── posts/               # Social Posts
│   └── settings/            # Settings
├── components/              # React components
│   ├── layout/              # Layout components
│   └── ui/                  # UI components
├── lib/                     # Utilities
│   ├── api/                 # API client & services
│   └── utils.ts             # Helper functions
└── .env.local               # Environment variables
```

## 🛠️ Tech Stack

- **Framework:** Next.js 14 (App Router)
- **Language:** TypeScript
- **Styling:** Tailwind CSS
- **HTTP Client:** Axios
- **Icons:** Lucide React

## 🔧 Environment Variables

```env
NEXT_PUBLIC_API_URL=http://localhost:8000
NEXT_PUBLIC_API_BASE_PATH=/api/v1
```

## 📦 Features

- ✅ Dashboard dengan statistik UMKM
- ✅ AI Content Generator
- ✅ AI Review Reply Generator
- 🔜 Social Posts Management
- 🔜 Settings & Analytics

## 🔌 Backend Connection

Pastikan backend API running di `http://localhost:8000`

---

**Dibuat untuk UMKM Indonesia** ❤️
