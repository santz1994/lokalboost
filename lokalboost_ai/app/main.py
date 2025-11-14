from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
from app.core.config import settings
from app.api.api_v1 import api_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Mengelola event startup dan shutdown aplikasi.
    Ini adalah cara modern di FastAPI untuk menggantikan event startup/shutdown.
    """
    print(f"--- {settings.PROJECT_NAME} Mulai Berjalan ---")
    
    # TODO:
    # Di sinilah Anda akan menginisialisasi koneksi database (DB Pool) Anda nanti.
    
    yield
    
    # TODO:
    # Di sinilah Anda akan menutup koneksi database (DB Pool) saat aplikasi berhenti.
    print(f"--- {settings.PROJECT_NAME} Berhenti ---")


# Inisialisasi aplikasi FastAPI utama
app = FastAPI(
    title=settings.PROJECT_NAME,
    openapi_url=f"{settings.API_V1_STR}/openapi.json",  # URL untuk dokumentasi OpenAPI
    description="Backend API untuk LokalBoost AI",
    version="1.0.0",
    lifespan=lifespan  # Menggunakan lifespan manager
)

# --- CORS Configuration ---
# Allow frontend to access the API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:3001", "http://localhost:3002"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# --- Endpoint Pengecekan Kesehatan (Health Check) ---

@app.get("/", include_in_schema=False)
def read_root():
    """
    Endpoint root tersembunyi untuk verifikasi cepat.
    """
    return {"message": f"Selamat datang di {settings.PROJECT_NAME}"}


@app.get("/health", tags=["Health Check"])
def health_check():
    """
    Endpoint 'Health Check' yang dapat diakses publik.
    Berguna untuk memverifikasi bahwa layanan berjalan dengan baik.
    """
    return {
        "status": "OK",
        "project_name": settings.PROJECT_NAME,
        "version": "1.0.0"
    }


# Include API V1 Router
app.include_router(api_router, prefix=settings.API_V1_STR)
