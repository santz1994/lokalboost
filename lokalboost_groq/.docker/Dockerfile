# Gunakan base image Python 3.11
FROM python:3.11-slim

# Tetapkan direktori kerja
WORKDIR /app

# Atur environment variable
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Install dependensi sistem jika perlu (misal: untuk PostgreSQL)
RUN apt-get update && apt-get install -y --no-install-recommends \
    gcc \
    postgresql-client \
    && rm -rf /var/lib/apt/lists/*

# Install dependensi Python
COPY requirements.txt .
RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir -r requirements.txt

# Salin kode aplikasi Anda
COPY ./app /app/app

# (Command akan dieksekusi oleh docker-compose)
