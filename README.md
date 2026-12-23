[README.md](https://github.com/user-attachments/files/36737361/README.md)
# Ev Fiyatı Tahmini (Bulut Bilişim Ödevi)

Evin alanını (m²) girince makine öğrenmesiyle tahmini fiyatı TL olarak gösteren web uygulaması.

**Canlı adres:** https://ev-fiyat-aliulas.onrender.com

## Kullanılan teknolojiler
- Python 3.12, Flask, gunicorn
- scikit-learn (Lineer Regresyon)
- Docker (`python:3.12-slim`)
- GitHub ve Render (ücretsiz web servisi)

## Mimari
GitHub deposu → Render, Dockerfile'dan imajı oluşturur → konteyner çalışır → herkese açık HTTPS adresi

## Model
- 600 örneklik temsili (sentetik) veri seti
- Girdiler: alan (zorunlu), oda sayısı ve bina yaşı (isteğe bağlı)
- %80 eğitim, %20 test; test R² ≈ 0,95
- R² sentetik veri üzerinde ölçülmüştür, gerçek piyasa doğruluğunu göstermez.

## Yerelde çalıştırma
```
docker build -t ev-fiyat .
docker run --rm -p 8080:8080 ev-fiyat
```
Tarayıcıda http://localhost:8080 adresini açın.

## Dosyalar
| Dosya | Görevi |
|---|---|
| `app.py` | Web sunucusu ve girdi kontrolü |
| `model.py` | Veri üretimi ve model eğitimi |
| `templates/index.html` | Arayüz |
| `Dockerfile`, `.dockerignore` | İmaj tanımı |
| `requirements.txt` | Python paketleri |
