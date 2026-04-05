FROM python:3.11-slim

WORKDIR /app

# Install dependency system (penting buat psycopg2)
RUN apt-get update && apt-get install -y \
    gcc \
    libpq-dev \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements dulu (biar cache optimal)
COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

# Baru copy semua code
COPY . .

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]