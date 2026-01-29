#!/bin/bash
# Script untuk cleanup file yang tidak terpakai
# Pilih salah satu opsi di bawah

echo "=== Document Analyzer - Cleanup Script ==="
echo ""
echo "Pilih opsi cleanup:"
echo "1. Cleanup Agresif (hapus semua file tidak terpakai)"
echo "2. Cleanup Konservatif (hapus hanya file yang benar-benar tidak berguna)"
echo "3. Arsip (pindahkan ke folder _unused/)"
echo "4. Batal"
echo ""
read -p "Pilihan (1-4): " choice

case $choice in
    1)
        echo "=== Cleanup Agresif ==="
        echo "Menghapus semua file yang tidak terpakai..."
        
        rm -v app/api/validate_api.py
        rm -v app/api/validate_batch.py
        rm -v app/api/rules_api.py
        rm -v app/services/ocr_service.py
        rm -v app/services/document_classifier.py
        rm -v app/services/cross_document_validator.py
        rm -v app/services/ktp_validator.py
        rm -v app/rules/cross_validation_rules.py
        
        echo "✅ Cleanup agresif selesai!"
        ;;
    
    2)
        echo "=== Cleanup Konservatif ==="
        echo "Menghapus hanya file yang sudah digantikan..."
        
        rm -v app/api/validate_api.py
        rm -v app/services/ocr_service.py
        
        echo "✅ Cleanup konservatif selesai!"
        ;;
    
    3)
        echo "=== Arsip File ==="
        echo "Memindahkan file ke folder _unused/..."
        
        mkdir -p app/_unused/api
        mkdir -p app/_unused/services
        mkdir -p app/_unused/rules
        
        mv -v app/api/validate_api.py app/_unused/api/ 2>/dev/null
        mv -v app/api/validate_batch.py app/_unused/api/ 2>/dev/null
        mv -v app/api/rules_api.py app/_unused/api/ 2>/dev/null
        mv -v app/services/ocr_service.py app/_unused/services/ 2>/dev/null
        mv -v app/services/document_classifier.py app/_unused/services/ 2>/dev/null
        mv -v app/services/cross_document_validator.py app/_unused/services/ 2>/dev/null
        mv -v app/services/ktp_validator.py app/_unused/services/ 2>/dev/null
        mv -v app/rules/cross_validation_rules.py app/_unused/rules/ 2>/dev/null
        
        echo "✅ File berhasil diarsipkan ke app/_unused/"
        ;;
    
    4)
        echo "❌ Dibatalkan"
        exit 0
        ;;
    
    *)
        echo "❌ Pilihan tidak valid"
        exit 1
        ;;
esac

echo ""
echo "Selesai!"
