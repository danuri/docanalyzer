# 📄 Document Intelligence & Validation System

**FastAPI-based Document Validation API** dengan **OCR + Rule-Based AI** untuk menganalisis, mengklasifikasikan, dan memvalidasi dokumen digital.

[![Python](https://img.shields.io/badge/Python-3.11+-blue.svg)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.104+-green.svg)](https://fastapi.tiangolo.com/)
[![Docker](https://img.shields.io/badge/Docker-Ready-blue.svg)](https://www.docker.com/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

---

## 🎯 Fitur Utama

- ✅ **OCR Multi-Format**: PDF dan Image (PNG, JPG, JPEG)
- ✅ **Entity Extraction**: Ekstraksi otomatis data penting dari dokumen
- ✅ **Rule-Based Validation**: Validasi berdasarkan aturan domain
- ✅ **Digital Signature Verification**: Verifikasi tanda tangan elektronik PSrE BSSN
- ✅ **QR Code Verification**: Validasi QR code pada dokumen
- ✅ **Confidence Scoring**: Skor kepercayaan hasil validasi
- ✅ **RESTful API**: FastAPI dengan dokumentasi otomatis (Swagger/ReDoc)
- ✅ **Docker Ready**: Deployment mudah dengan Docker Compose

---

## 📄 Jenis Dokumen yang Didukung

| Dokumen | Validasi |
|---------|----------|
| **Ijazah** | Nama, Institusi, Program Studi, Tahun Kelulusan |
| **Surat Keputusan (SK)** | Nomor SK, Instansi, Nama, NIP, Tanggal |
| **Sertifikat** | Nama Peserta, Penyelenggara, Tanggal |

> **Note**: Sistem ini untuk **pre-validation otomatis**, bukan pengganti verifikasi hukum resmi.

---

## 🏗️ Arsitektur Sistem

```
┌─────────────────┐
│  Upload File    │ (PDF/Image)
│  (PDF/Image)    │
└────────┬────────┘
         ↓
┌─────────────────┐
│   OCR Engine    │ (Tesseract + Poppler)
│  (Pytesseract)  │
└────────┬────────┘
         ↓
┌─────────────────┐
│     Entity      │ (Regex Pattern Matching)
│   Extractor     │
└────────┬────────┘
         ↓
┌─────────────────┐
│   Document      │ (Rule-Based Validation)
│   Validator     │
└────────┬────────┘
         ↓
┌─────────────────┐
│   Signature &   │ (PyHanko + ZBar)
│  QR Verifier    │
└────────┬────────┘
         ↓
┌─────────────────┐
│ Final Decision  │ (Confidence Score)
└─────────────────┘
```

---

## 🚀 Quick Start

### Option 1: Docker (Recommended)

```bash
# Clone repository
git clone <repository-url>
cd docanalyzer

# Build and run
docker-compose up -d

# Check logs
docker-compose logs -f

# Access API
open http://localhost:8000/docs
```

### Option 2: Local Development

#### Prerequisites
- Python 3.11+
- Tesseract OCR ([Download](https://github.com/UB-Mannheim/tesseract/wiki))
- Poppler ([Download](https://github.com/oschwartz10612/poppler-windows/releases/))

#### Installation

```bash
# Create virtual environment
python -m venv .venv
.venv\Scripts\activate  # Windows
# source .venv/bin/activate  # Linux/Mac

# Install dependencies
pip install -r requirements.txt

# Set environment variables (Windows only)
set POPPLER_PATH=C:\poppler\Library\bin

# Run server
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

---

## 📚 API Documentation

### Base URL
```
http://localhost:8000
```

### Interactive Documentation
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

### Main Endpoint

#### Validate Document
```http
POST /api/validate/{doc_type}
```

**Parameters:**
- `doc_type` (path): Type of document (`IJAZAH`, `SK`, `SERTIFIKAT`)
- `file` (form-data): Document file (PDF or Image)

**Example Request:**
```bash
curl -X POST "http://localhost:8000/api/validate/IJAZAH" \
  -H "Content-Type: multipart/form-data" \
  -F "file=@ijazah.pdf"
```

**Example Response:**
```json
{
  "doc_type": "IJAZAH",
  "filename": "ijazah.pdf",
  "entities": {
    "NAMA": "John Doe",
    "INSTITUSI": "Universitas Indonesia",
    "PROGRAM_STUDI": "Teknik Informatika",
    "TAHUN": "2023"
  },
  "content_validation": {
    "valid": true,
    "score": 85,
    "issues": []
  },
  "digital_signature": {
    "checked": true,
    "signed": true,
    "valid": true,
    "psre_valid": true,
    "issuer": "CN=BSSN",
    "signer": "CN=Universitas Indonesia"
  },
  "qr_verification": {
    "checked": true,
    "qr_found": true,
    "valid": true,
    "type": "URL",
    "target": "https://verify.example.com/123"
  },
  "final_valid": true
}
```

---

## 📁 Project Structure

```
docanalyzer/
├── Dockerfile                      # Docker image configuration
├── docker-compose.yml              # Docker Compose setup
├── requirements.txt                # Python dependencies
├── README.md                       # This file
├── DOCKER_DEPLOYMENT.md            # Docker deployment guide
├── QUICK_REFERENCE.md              # Quick reference commands
├── UNUSED_FILES.md                 # Unused files documentation
├── CHANGES_SUMMARY.md              # Change log
│
├── app/
│   ├── main.py                     # FastAPI application entry point
│   ├── config.py                   # Configuration
│   │
│   ├── api/                        # API endpoints
│   │   └── validate.py             # Main validation endpoint
│   │
│   ├── services/                   # Business logic
│   │   ├── pdf_service.py          # PDF/Image OCR
│   │   ├── entity_extractor.py     # Entity extraction
│   │   ├── document_validator.py   # Document validation
│   │   ├── signature_verifier.py   # Digital signature verification
│   │   ├── qr_verifier.py          # QR code verification
│   │   ├── final_decision.py       # Final decision logic
│   │   ├── institution_validator.py # Institution validation
│   │   └── title_validator.py      # Title validation
│   │
│   ├── core/                       # Core modules
│   │   └── rules_loader.py         # Rules loading
│   │
│   ├── utils/                      # Utilities
│   │   ├── fuzzy_utils.py          # Fuzzy matching
│   │   └── text_normalizer.py      # Text normalization
│   │
│   ├── models/                     # Data models
│   │   └── schemas.py              # Pydantic schemas
│   │
│   ├── data/                       # Data files
│   │   └── institution_whitelist.json # Trusted institutions
│   │
│   ├── rules/                      # Validation rules
│   │   └── document_rules.json     # Document validation rules
│   │
│   ├── certs/                      # Digital signature certificates
│   │   └── *.pem                   # PSrE BSSN certificates
│   │
│   └── tests/                      # Unit tests
│       └── test_validation.py
```

---

## 🔧 Configuration

### Document Rules
Edit `app/rules/document_rules.json` to customize validation rules:

```json
{
  "IJAZAH": {
    "doc_type": "IJAZAH",
    "title_keywords": ["IJAZAH", "DIPLOMA"],
    "required_fields": ["NAMA", "INSTITUSI", "PROGRAM_STUDI"],
    "optional_fields": ["TAHUN", "TANGGAL_LULUS"],
    "score_threshold": 70
  }
}
```

### Institution Whitelist
Edit `app/data/institution_whitelist.json` to add trusted institutions:

```json
{
  "universities": [
    "Universitas Indonesia",
    "Institut Teknologi Bandung",
    "Universitas Gadjah Mada"
  ]
}
```

### Digital Signature Certificates
Add PSrE BSSN trusted certificates to `app/certs/`:
- Format: PEM
- Naming: `*.pem`

---

## 🧠 Technology Stack

### Backend
- **FastAPI** - Modern web framework
- **Uvicorn** - ASGI server
- **Pydantic** - Data validation

### OCR & Image Processing
- **Pytesseract** - OCR engine (Tesseract wrapper)
- **pdf2image** - PDF to image conversion
- **Pillow** - Image processing
- **OpenCV** - Computer vision
- **pyzbar** - QR code reading

### Text Processing
- **RapidFuzz** - Fuzzy string matching
- **Regex** - Pattern matching

### Digital Signature
- **PyHanko** - PDF signature verification
- **Cryptography** - Certificate handling

---

## 🔍 How It Works

### 1. OCR Processing
- Convert PDF to images (Poppler)
- Extract text using Tesseract OCR
- Support Indonesian language (`lang="ind"`)

### 2. Entity Extraction
- Pattern matching dengan Regex
- Extract: Nama, NIP, Nomor SK, Tanggal, dll.
- Confidence scoring per entity

### 3. Document Validation
- Check required fields
- Validate institution (whitelist)
- Validate title keywords
- Fuzzy matching untuk typo tolerance

### 4. Digital Signature Verification
- Extract embedded signatures dari PDF
- Verify certificate chain
- Check PSrE BSSN trusted roots
- Validate signature integrity

### 5. QR Code Verification
- Detect QR codes dalam dokumen
- Verify URL accessibility
- Extract QR data

### 6. Final Decision
- Aggregate all validation results
- Calculate confidence score
- Return final verdict

---

## 📊 Validation Scoring

| Score | Status | Action |
|-------|--------|--------|
| 0-59 | ❌ **Invalid** | Reject document |
| 60-79 | ⚠️ **Review** | Manual verification required |
| 80-100 | ✅ **Valid** | Accept (pre-validation) |

---

## 🔐 Security & Privacy

### Best Practices
- ✅ Temporary files auto-deleted after processing
- ✅ No permanent storage of uploaded documents
- ✅ Hash sensitive data (NIK, NIP) if logging
- ✅ Use HTTPS in production
- ✅ Implement rate limiting
- ✅ Validate file types and sizes

### Production Recommendations
- Use reverse proxy (Nginx/Traefik)
- Enable CORS properly
- Implement authentication/authorization
- Setup monitoring and logging
- Regular security audits

> **Warning**: Data pribadi (KTP, NIK) adalah data sensitif. Wajib mengikuti SOP keamanan data.

---

## 🐳 Docker Deployment

### Build and Run
```bash
# Build image
docker-compose build

# Run in background
docker-compose up -d

# View logs
docker-compose logs -f docanalyzer-api

# Stop
docker-compose down
```

### Environment Variables
```yaml
environment:
  - PYTHONUNBUFFERED=1
  - TESSDATA_PREFIX=/usr/share/tesseract-ocr/5/tessdata
```

### Volume Mounting
```yaml
volumes:
  - ./app/data:/app/app/data           # Institution whitelist
  - ./app/rules:/app/app/rules         # Validation rules
  - ./app/certs:/app/app/certs         # Certificates
```

**Full Guide**: See [DOCKER_DEPLOYMENT.md](DOCKER_DEPLOYMENT.md)

---

## 🧪 Testing

### Manual Testing
```bash
# Test with curl
curl -X POST "http://localhost:8000/api/validate/IJAZAH" \
  -F "file=@test_ijazah.pdf"

# Test with Python
import requests

url = "http://localhost:8000/api/validate/IJAZAH"
files = {"file": open("test_ijazah.pdf", "rb")}
response = requests.post(url, files=files)
print(response.json())
```

### Unit Tests
```bash
# Run tests
pytest app/tests/

# With coverage
pytest --cov=app app/tests/
```

---

## 🛠️ Troubleshooting

### OCR Not Working
```bash
# Check Tesseract installation
tesseract --version
tesseract --list-langs  # Should show: ind

# Windows: Install from
# https://github.com/UB-Mannheim/tesseract/wiki
```

### PDF Processing Error
```bash
# Check Poppler installation
pdftoppm -v

# Windows: Set environment variable
set POPPLER_PATH=C:\poppler\Library\bin
```

### Docker Issues
```bash
# Clean rebuild
docker-compose down
docker system prune -a
docker-compose build --no-cache
docker-compose up -d
```

**Full Troubleshooting**: See [DOCKER_DEPLOYMENT.md](DOCKER_DEPLOYMENT.md)

---

## 📖 Documentation

| File | Description |
|------|-------------|
| [README.md](README.md) | This file - Project overview |
| [QUICK_REFERENCE.md](QUICK_REFERENCE.md) | Quick reference commands |
| [DOCKER_DEPLOYMENT.md](DOCKER_DEPLOYMENT.md) | Docker deployment guide |
| [UNUSED_FILES.md](UNUSED_FILES.md) | Unused files documentation |
| [CHANGES_SUMMARY.md](CHANGES_SUMMARY.md) | Change log and updates |

---

## 🚀 Roadmap

### Current Features
- ✅ OCR multi-format (PDF, Image)
- ✅ Entity extraction
- ✅ Rule-based validation
- ✅ Digital signature verification
- ✅ QR code verification
- ✅ Docker deployment

### Future Enhancements
- 🔲 Batch validation API
- 🔲 Rules management API
- 🔲 Auto document classification
- 🔲 Cross-document validation
- 🔲 KTP validation support
- 🔲 Layout-aware OCR
- 🔲 Machine learning classifier
- 🔲 Web dashboard
- 🔲 Face matching untuk KTP

---

## 📚 Use Cases

Sistem ini cocok untuk:
- ✅ Sistem SDM / HR Management
- ✅ Administrasi kepegawaian
- ✅ Screening dokumen digital
- ✅ Pre-validation otomatis
- ✅ Document verification service

**Catatan**: Tidak menggantikan proses verifikasi hukum resmi.

---

## 🤝 Contributing

Contributions are welcome! Please:
1. Fork the repository
2. Create feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit changes (`git commit -m 'Add AmazingFeature'`)
4. Push to branch (`git push origin feature/AmazingFeature`)
5. Open Pull Request

---

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 👥 Authors

- **Your Name** - Initial work

---

## 🙏 Acknowledgments

- [Tesseract OCR](https://github.com/tesseract-ocr/tesseract) - OCR engine
- [FastAPI](https://fastapi.tiangolo.com/) - Web framework
- [PyHanko](https://github.com/MatthiasValvekens/pyHanko) - PDF signature verification
- [BSSN](https://bssn.go.id/) - PSrE digital signature standards

---

## 📞 Support

For issues or questions:
1. Check [QUICK_REFERENCE.md](QUICK_REFERENCE.md)
2. Check [DOCKER_DEPLOYMENT.md](DOCKER_DEPLOYMENT.md)
3. Review logs: `docker-compose logs -f`
4. Open GitHub issue

---

**Version**: 1.0.0  
**Last Updated**: 2026-01-29  
**Status**: ✅ Production Ready

---

Made with ❤️ using FastAPI and Python
