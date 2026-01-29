# Script untuk cleanup file yang tidak terpakai (Windows PowerShell)
# Pilih salah satu opsi

Write-Host "=== Document Analyzer - Cleanup Script ===" -ForegroundColor Cyan
Write-Host ""
Write-Host "Pilih opsi cleanup:"
Write-Host "1. Cleanup Agresif (hapus semua file tidak terpakai)"
Write-Host "2. Cleanup Konservatif (hapus hanya file yang benar-benar tidak berguna)"
Write-Host "3. Arsip (pindahkan ke folder _unused/)"
Write-Host "4. Batal"
Write-Host ""

$choice = Read-Host "Pilihan (1-4)"

switch ($choice) {
    "1" {
        Write-Host "=== Cleanup Agresif ===" -ForegroundColor Yellow
        Write-Host "Menghapus semua file yang tidak terpakai..."
        
        $files = @(
            "app\api\validate_api.py",
            "app\api\validate_batch.py",
            "app\api\rules_api.py",
            "app\services\ocr_service.py",
            "app\services\document_classifier.py",
            "app\services\cross_document_validator.py",
            "app\services\ktp_validator.py",
            "app\rules\cross_validation_rules.py"
        )
        
        foreach ($file in $files) {
            if (Test-Path $file) {
                Remove-Item $file -Verbose
            } else {
                Write-Host "File tidak ditemukan: $file" -ForegroundColor Gray
            }
        }
        
        Write-Host "✅ Cleanup agresif selesai!" -ForegroundColor Green
    }
    
    "2" {
        Write-Host "=== Cleanup Konservatif ===" -ForegroundColor Yellow
        Write-Host "Menghapus hanya file yang sudah digantikan..."
        
        $files = @(
            "app\api\validate_api.py",
            "app\services\ocr_service.py"
        )
        
        foreach ($file in $files) {
            if (Test-Path $file) {
                Remove-Item $file -Verbose
            } else {
                Write-Host "File tidak ditemukan: $file" -ForegroundColor Gray
            }
        }
        
        Write-Host "✅ Cleanup konservatif selesai!" -ForegroundColor Green
    }
    
    "3" {
        Write-Host "=== Arsip File ===" -ForegroundColor Yellow
        Write-Host "Memindahkan file ke folder _unused/..."
        
        # Buat folder
        New-Item -ItemType Directory -Force -Path "app\_unused\api" | Out-Null
        New-Item -ItemType Directory -Force -Path "app\_unused\services" | Out-Null
        New-Item -ItemType Directory -Force -Path "app\_unused\rules" | Out-Null
        
        # Pindahkan file
        $moveMap = @{
            "app\api\validate_api.py" = "app\_unused\api\"
            "app\api\validate_batch.py" = "app\_unused\api\"
            "app\api\rules_api.py" = "app\_unused\api\"
            "app\services\ocr_service.py" = "app\_unused\services\"
            "app\services\document_classifier.py" = "app\_unused\services\"
            "app\services\cross_document_validator.py" = "app\_unused\services\"
            "app\services\ktp_validator.py" = "app\_unused\services\"
            "app\rules\cross_validation_rules.py" = "app\_unused\rules\"
        }
        
        foreach ($source in $moveMap.Keys) {
            if (Test-Path $source) {
                $dest = $moveMap[$source]
                Move-Item $source $dest -Verbose -Force
            } else {
                Write-Host "File tidak ditemukan: $source" -ForegroundColor Gray
            }
        }
        
        Write-Host "✅ File berhasil diarsipkan ke app\_unused\" -ForegroundColor Green
    }
    
    "4" {
        Write-Host "❌ Dibatalkan" -ForegroundColor Red
        exit 0
    }
    
    default {
        Write-Host "❌ Pilihan tidak valid" -ForegroundColor Red
        exit 1
    }
}

Write-Host ""
Write-Host "Selesai!" -ForegroundColor Cyan
