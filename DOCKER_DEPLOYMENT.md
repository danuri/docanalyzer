# 🐳 Docker Deployment Guide - Document Analyzer

## Quick Start

### 1. Build dan Run dengan Docker Compose

```bash
# Build image
docker-compose build

# Run container
docker-compose up -d

# Check logs
docker-compose logs -f

# Stop container
docker-compose down
```

Aplikasi akan berjalan di: **http://localhost:8000**

API Documentation: **http://localhost:8000/docs**

---

## 📋 Prerequisites

### System Requirements
- Docker Engine 20.10+
- Docker Compose 2.0+
- Minimum 2GB RAM
- 5GB disk space

### External Dependencies (Sudah terinstall di Docker image)
- Tesseract OCR (dengan bahasa Indonesia)
- Poppler (untuk PDF processing)
- OpenCV (untuk image processing)
- ZBar (untuk QR code reading)

---

## 🔧 Configuration

### Environment Variables

Edit `docker-compose.yml` untuk mengubah konfigurasi:

```yaml
environment:
  - PYTHONUNBUFFERED=1
  - TESSDATA_PREFIX=/usr/share/tesseract-ocr/5/tessdata
  # Tambahkan environment variables lain jika diperlukan
```

### Port Mapping

Default port: `8000:8000`

Untuk mengubah port eksternal:
```yaml
ports:
  - "9000:8000"  # Akses via port 9000
```

### Volume Mounting

Data yang di-mount:
- `./app/data` - Institution whitelist
- `./app/rules` - Document validation rules
- `./app/certs` - Digital signature certificates
- `/tmp/docanalyzer` - Temporary files

---

## 🚀 Usage

### Test API

```bash
# Health check
curl http://localhost:8000/docs

# Upload dan validasi dokumen
curl -X POST "http://localhost:8000/api/validate/IJAZAH" \
  -H "accept: application/json" \
  -H "Content-Type: multipart/form-data" \
  -F "file=@/path/to/document.pdf"
```

### Supported Document Types
- `IJAZAH` - Ijazah/Diploma
- `SK` - Surat Keputusan
- `SERTIFIKAT` - Sertifikat
- (Lihat `app/rules/document_rules.json` untuk daftar lengkap)

---

## 🔍 Monitoring

### View Logs
```bash
# Real-time logs
docker-compose logs -f docanalyzer-api

# Last 100 lines
docker-compose logs --tail=100 docanalyzer-api
```

### Health Check
```bash
# Manual health check
docker-compose exec docanalyzer-api curl http://localhost:8000/docs

# Check container status
docker-compose ps
```

### Resource Usage
```bash
# Monitor resource usage
docker stats docanalyzer-api
```

---

## 🛠️ Development Mode

### Enable Hot Reload

Uncomment volume mounting di `docker-compose.yml`:
```yaml
volumes:
  - ./app:/app/app  # Enable hot reload
```

Rebuild dan restart:
```bash
docker-compose down
docker-compose up --build
```

### Access Container Shell
```bash
docker-compose exec docanalyzer-api bash
```

### Run Tests Inside Container
```bash
docker-compose exec docanalyzer-api pytest app/tests/
```

---

## 📦 Production Deployment

### Build Production Image

1. Comment out development volumes di `docker-compose.yml`:
```yaml
volumes:
  # - ./app:/app/app  # Disable for production
  - ./app/data:/app/app/data
  - ./app/rules:/app/app/rules
  - ./app/certs:/app/app/certs
```

2. Build optimized image:
```bash
docker-compose build --no-cache
```

3. Run with restart policy:
```bash
docker-compose up -d
```

### Security Considerations

1. **Certificates**: Pastikan file di `app/certs/` adalah trusted certificates
2. **Sensitive Data**: Jangan commit file sensitif ke Git
3. **Network**: Gunakan reverse proxy (Nginx/Traefik) untuk production
4. **Firewall**: Batasi akses ke port 8000

### Reverse Proxy Example (Nginx)

```nginx
server {
    listen 80;
    server_name docanalyzer.example.com;

    location / {
        proxy_pass http://localhost:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
        
        # Increase timeout for large file uploads
        proxy_read_timeout 300;
        proxy_connect_timeout 300;
        proxy_send_timeout 300;
    }
}
```

---

## 🐛 Troubleshooting

### Container Won't Start

```bash
# Check logs
docker-compose logs docanalyzer-api

# Rebuild from scratch
docker-compose down
docker-compose build --no-cache
docker-compose up
```

### OCR Not Working

Pastikan Tesseract terinstall dengan bahasa Indonesia:
```bash
docker-compose exec docanalyzer-api tesseract --list-langs
# Should show: ind (Indonesian)
```

### PDF Processing Error

Pastikan Poppler terinstall:
```bash
docker-compose exec docanalyzer-api pdftoppm -v
```

### Memory Issues

Increase Docker memory limit:
```yaml
services:
  docanalyzer-api:
    deploy:
      resources:
        limits:
          memory: 4G
        reservations:
          memory: 2G
```

### Permission Errors

Fix file permissions:
```bash
sudo chown -R 1000:1000 app/data app/rules app/certs
```

---

## 📊 Performance Tuning

### Optimize for Large Files

Edit `docker-compose.yml`:
```yaml
environment:
  - UVICORN_WORKERS=4  # Multiple workers
  - UVICORN_TIMEOUT_KEEP_ALIVE=120
```

### Limit File Size

Tambahkan di Nginx atau application level:
```nginx
client_max_body_size 50M;
```

---

## 🔄 Updates

### Update Application Code

```bash
# Pull latest code
git pull

# Rebuild and restart
docker-compose down
docker-compose build
docker-compose up -d
```

### Update Dependencies

Edit `requirements.txt`, then:
```bash
docker-compose build --no-cache
docker-compose up -d
```

---

## 📝 Maintenance

### Cleanup Old Images

```bash
# Remove unused images
docker image prune -a

# Remove unused volumes
docker volume prune
```

### Backup Data

```bash
# Backup rules and data
tar -czf backup-$(date +%Y%m%d).tar.gz app/data app/rules app/certs

# Restore
tar -xzf backup-20260129.tar.gz
```

---

## 📞 Support

Untuk masalah atau pertanyaan:
1. Check logs: `docker-compose logs -f`
2. Verify health: `curl http://localhost:8000/docs`
3. Review documentation: `README.md`

---

**Last Updated**: 2026-01-29
