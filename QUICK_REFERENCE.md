# 🚀 Quick Reference - Document Analyzer

## 📦 Installation

### Local Development (Windows)
```bash
# Install dependencies
pip install -r requirements.txt

# Run server
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### Docker Deployment
```bash
# Build and run
docker-compose up -d

# View logs
docker-compose logs -f

# Stop
docker-compose down
```

---

## 🔗 API Endpoints

**Base URL**: `http://localhost:8000`

### Main Endpoint
```bash
POST /api/validate/{doc_type}
```

**Supported doc_type**:
- `IJAZAH` - Ijazah/Diploma
- `SK` - Surat Keputusan  
- `SERTIFIKAT` - Sertifikat

**Example**:
```bash
curl -X POST "http://localhost:8000/api/validate/IJAZAH" \
  -H "Content-Type: multipart/form-data" \
  -F "file=@document.pdf"
```

### Documentation
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

---

## 📁 Important Files

### Configuration
- `app/rules/document_rules.json` - Validation rules
- `app/data/institution_whitelist.json` - Trusted institutions
- `app/certs/*.pem` - Digital signature certificates

### Code
- `app/main.py` - Entry point
- `app/api/validate.py` - Main API endpoint
- `app/services/` - Business logic

---

## 🛠️ Common Commands

### Docker
```bash
# Build
docker-compose build

# Run
docker-compose up -d

# Logs
docker-compose logs -f

# Restart
docker-compose restart

# Stop
docker-compose down

# Shell access
docker-compose exec docanalyzer-api bash
```

### Development
```bash
# Install dependencies
pip install -r requirements.txt

# Run with auto-reload
uvicorn app.main:app --reload

# Run tests
pytest app/tests/
```

### Cleanup Unused Files
```bash
# Windows
.\cleanup.ps1

# Linux/Mac
chmod +x cleanup.sh
./cleanup.sh
```

---

## 🔍 Troubleshooting

### OCR Not Working
```bash
# Check Tesseract
tesseract --version
tesseract --list-langs  # Should show: ind

# Windows: Install Tesseract
# Download from: https://github.com/UB-Mannheim/tesseract/wiki
```

### PDF Processing Error
```bash
# Check Poppler
pdftoppm -v

# Windows: Set environment variable
set POPPLER_PATH=C:\poppler\Library\bin
```

### Docker Build Failed
```bash
# Clean build
docker-compose down
docker system prune -a
docker-compose build --no-cache
```

---

## 📊 Response Format

```json
{
  "doc_type": "IJAZAH",
  "filename": "document.pdf",
  "entities": {
    "NAMA": "John Doe",
    "INSTITUSI": "Universitas Indonesia",
    ...
  },
  "content_validation": {
    "valid": true,
    "score": 85,
    "issues": []
  },
  "digital_signature": {
    "signed": true,
    "valid": true,
    "psre_valid": true
  },
  "qr_verification": {
    "qr_found": true,
    "valid": true
  },
  "final_valid": true
}
```

---

## 🔐 Security Notes

- Don't commit sensitive files (certs, data) to Git
- Use HTTPS in production
- Implement rate limiting
- Validate file types and sizes
- Use reverse proxy (Nginx/Traefik)

---

## 📚 Documentation Files

- `README.md` - Project overview
- `DOCKER_DEPLOYMENT.md` - Docker deployment guide
- `UNUSED_FILES.md` - File cleanup guide
- `CHANGES_SUMMARY.md` - Change log
- `QUICK_REFERENCE.md` - This file

---

## 🆘 Support

1. Check logs: `docker-compose logs -f`
2. Verify health: `curl http://localhost:8000/docs`
3. Review documentation
4. Check GitHub issues

---

**Version**: 1.0  
**Last Updated**: 2026-01-29
