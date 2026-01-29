# File Tidak Terpakai - Document Analyzer

## ⚠️ File yang Dapat Dihapus

Berikut adalah daftar file yang **TIDAK DIGUNAKAN** dalam aplikasi saat ini dan dapat dihapus untuk membersihkan codebase:

### 1. API Endpoints yang Tidak Aktif

#### `app/api/validate_api.py`
- **Status**: Tidak digunakan di `main.py`
- **Alasan**: Endpoint lama yang sudah digantikan oleh `validate.py`
- **Fungsi**: Endpoint `/validate` dengan auto-classification
- **Aman dihapus**: ✅ Ya

#### `app/api/validate_batch.py`
- **Status**: Tidak digunakan di `main.py`
- **Alasan**: Endpoint batch validation tidak diregister
- **Fungsi**: Endpoint `/api/validate/batch` untuk validasi multiple files
- **Aman dihapus**: ✅ Ya (atau bisa diaktifkan jika diperlukan)

#### `app/api/rules_api.py`
- **Status**: Tidak digunakan di `main.py`
- **Alasan**: Endpoint rules management tidak diregister
- **Fungsi**: GET/POST `/rules` untuk manage rules
- **Aman dihapus**: ⚠️ Mungkin berguna untuk admin panel

### 2. Services yang Tidak Terpakai

#### `app/services/ocr_service.py`
- **Status**: Tidak digunakan
- **Alasan**: Sudah digantikan oleh `pdf_service.py`
- **Fungsi**: `extract_text_from_pdf()` - OCR dari PDF bytes
- **Aman dihapus**: ✅ Ya

#### `app/services/document_classifier.py`
- **Status**: Tidak digunakan di endpoint aktif
- **Alasan**: Endpoint saat ini menggunakan doc_type dari parameter URL
- **Fungsi**: Auto-classify document berdasarkan keywords
- **Aman dihapus**: ⚠️ Mungkin berguna untuk auto-detection

#### `app/services/cross_document_validator.py`
- **Status**: Tidak digunakan
- **Alasan**: Fitur cross-validation belum diimplementasi
- **Fungsi**: Validasi konsistensi antar dokumen
- **Aman dihapus**: ⚠️ Fitur future yang mungkin berguna

#### `app/services/ktp_validator.py`
- **Status**: Tidak digunakan
- **Alasan**: Tidak ada rules untuk KTP di document_rules.json
- **Fungsi**: Validasi NIK dan format KTP
- **Aman dihapus**: ⚠️ Mungkin berguna jika menambah support KTP

### 3. Rules yang Tidak Terpakai

#### `app/rules/cross_validation_rules.py`
- **Status**: Tidak digunakan
- **Alasan**: `cross_document_validator.py` tidak digunakan
- **Fungsi**: Rules untuk cross-document validation
- **Aman dihapus**: ⚠️ Terkait dengan fitur future

### 4. Test Files

#### `app/tests/test_validation.py`
- **Status**: File test (opsional)
- **Alasan**: Tidak ada test runner di project
- **Fungsi**: Unit tests
- **Aman dihapus**: ⚠️ Sebaiknya dipertahankan untuk development

---

## 📊 Ringkasan

### File yang AMAN DIHAPUS (100%):
1. `app/api/validate_api.py` - Endpoint lama
2. `app/services/ocr_service.py` - Sudah digantikan

### File yang MUNGKIN BERGUNA (Pertimbangkan):
1. `app/api/validate_batch.py` - Batch validation
2. `app/api/rules_api.py` - Rules management
3. `app/services/document_classifier.py` - Auto-classification
4. `app/services/cross_document_validator.py` - Cross validation
5. `app/services/ktp_validator.py` - KTP support
6. `app/rules/cross_validation_rules.py` - Cross validation rules

### File yang SEBAIKNYA DIPERTAHANKAN:
1. `app/tests/test_validation.py` - Testing

---

## 🔧 Rekomendasi

### Opsi 1: Cleanup Agresif
Hapus semua file yang tidak terpakai untuk codebase yang lebih clean:
```bash
# Hapus file yang tidak terpakai
rm app/api/validate_api.py
rm app/api/validate_batch.py
rm app/api/rules_api.py
rm app/services/ocr_service.py
rm app/services/document_classifier.py
rm app/services/cross_document_validator.py
rm app/services/ktp_validator.py
rm app/rules/cross_validation_rules.py
```

### Opsi 2: Cleanup Konservatif (REKOMENDASI)
Hapus hanya file yang benar-benar tidak berguna:
```bash
# Hapus file yang sudah digantikan
rm app/api/validate_api.py
rm app/services/ocr_service.py
```

### Opsi 3: Arsip
Pindahkan ke folder `_unused/` untuk referensi:
```bash
mkdir -p app/_unused/api app/_unused/services app/_unused/rules
mv app/api/validate_api.py app/_unused/api/
mv app/api/validate_batch.py app/_unused/api/
mv app/api/rules_api.py app/_unused/api/
mv app/services/ocr_service.py app/_unused/services/
mv app/services/document_classifier.py app/_unused/services/
mv app/services/cross_document_validator.py app/_unused/services/
mv app/services/ktp_validator.py app/_unused/services/
mv app/rules/cross_validation_rules.py app/_unused/rules/
```

---

## ✅ File yang AKTIF DIGUNAKAN

Berikut file yang **HARUS DIPERTAHANKAN**:

### Core Application
- `app/main.py` - Entry point
- `app/config.py` - Configuration

### Active API
- `app/api/validate.py` - Main validation endpoint

### Active Services
- `app/services/pdf_service.py` - PDF/Image OCR
- `app/services/entity_extractor.py` - Entity extraction
- `app/services/document_validator.py` - Document validation
- `app/services/signature_verifier.py` - Digital signature
- `app/services/qr_verifier.py` - QR code verification
- `app/services/final_decision.py` - Final decision logic
- `app/services/institution_validator.py` - Institution validation
- `app/services/title_validator.py` - Title validation
- `app/services/rule_manager.py` - Rules loader

### Core Modules
- `app/core/rules_loader.py` - Rules loading

### Utilities
- `app/utils/fuzzy_utils.py` - Fuzzy matching
- `app/utils/text_normalizer.py` - Text normalization

### Data & Rules
- `app/data/institution_whitelist.json` - Institution whitelist
- `app/rules/document_rules.json` - Document validation rules

### Models
- `app/models/schemas.py` - Pydantic schemas

---

**Tanggal Analisis**: 2026-01-29
**Versi**: 1.0
