import os
from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import model_validator
from typing import Optional, Any

class Settings(BaseSettings):
    """
    Kelas untuk mengelola semua konfigurasi dan rahasia aplikasi.
    Membaca variabel dari file .env secara otomatis.
    """

    # Konfigurasi Pydantic-Settings untuk membaca file .env
    model_config = SettingsConfigDict(
        env_file=os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), '.env'),
        env_file_encoding="utf-8",
        case_sensitive=True
    )

    # --- Pengaturan Proyek Inti ---
    PROJECT_NAME: str = "LokalBoost AI"
    API_V1_STR: str = "/api/v1"

    # --- Pengaturan Database (PostgreSQL) ---
    # Variabel ini WAJIB ada di file .env Anda
    DB_USER: str
    DB_PASS: str
    DB_NAME: str
    DB_HOST: str = "db"  # Nama service di docker-compose
    DB_PORT: int = 5432

    # Variabel ini akan dibuat secara dinamis
    DATABASE_URL: Optional[str] = None

    @model_validator(mode='before')
    def build_database_url(cls, v: dict[str, Any]) -> dict[str, Any]:
        """
        Membuat DATABASE_URL secara dinamis jika belum diatur.
        """
        if isinstance(v, dict) and v.get('DATABASE_URL') is None:
            # Ambil nilai dari input (yang akan dibaca dari .env)
            db_user = v.get('DB_USER')
            db_pass = v.get('DB_PASS')
            db_host = v.get('DB_HOST')
            db_port = v.get('DB_PORT')
            db_name = v.get('DB_NAME')

            # Pastikan semua komponen ada sebelum membangun URL
            if all([db_user, db_pass, db_host, db_port, db_name]):
                v['DATABASE_URL'] = f"postgresql+psycopg2://{db_user}:{db_pass}@{db_host}:{db_port}/{db_name}"
            else:
                # Jika ada yang hilang, ini akan gagal saat validasi, yang mana itu bagus.
                pass 
        return v

    # --- Pengaturan Redis ---
    REDIS_HOST: str = "redis" # Nama service di docker-compose
    REDIS_PORT: int = 6379

    # --- Kunci API (Rahasia) ---
    # WAJIB ada di file .env
    OPENAI_API_KEY: str
    
    # --- AI Provider Configuration ---
    # Pilihan: 'openai', 'ollama', 'groq', 'mock'
    AI_PROVIDER: str = "mock"
    
    # Ollama Configuration (untuk AI_PROVIDER=ollama)
    OLLAMA_BASE_URL: str = "http://localhost:11434"
    OLLAMA_MODEL: str = "llama3.2"
    
    # Groq Configuration (untuk AI_PROVIDER=groq)
    GROQ_API_KEY: str = "gsk-your-groq-api-key-here"
    GROQ_MODEL: str = "llama-3.1-8b-instant"

# --- Instance Singleton ---
# Impor 'settings' ini dari file lain untuk mengakses konfigurasi
settings = Settings()

# Untuk debugging saat pertama kali menjalankan (opsional)
if __name__ == "__main__":
    print("--- Konfigurasi Berhasil Dimuat ---")
    print(f"Project Name: {settings.PROJECT_NAME}")
    print(f"Database URL: {settings.DATABASE_URL}")
    print(f"Redis Host: {settings.REDIS_HOST}")
    print(f"OpenAI Key: ...{settings.OPENAI_API_KEY[-4:]}")
    print("-----------------------------------")