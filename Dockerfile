# Resmi, hafif Python imajı
FROM python:3.12-slim

# Loglar anında görünsün, .pyc dosyası oluşmasın
ENV PYTHONUNBUFFERED=1 PYTHONDONTWRITEBYTECODE=1
WORKDIR /app

# Önce sadece bağımlılıklar: kod değişse de bu katman önbellekten gelir
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# Güvenlik: root yerine normal kullanıcıyla çalıştır
RUN useradd --create-home appuser
USER appuser

# Bulut platformu PORT verirse o kullanılır, vermezse 8080
ENV PORT=8080
EXPOSE 8080

CMD ["sh", "-c", "exec gunicorn --bind 0.0.0.0:${PORT} --workers 1 --threads 4 app:app"]
