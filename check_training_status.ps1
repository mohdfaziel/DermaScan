# DermaScan - Training Status Monitor
Write-Host "`n============================================" -ForegroundColor Cyan
Write-Host "   DermaScan Training Status Monitor" -ForegroundColor Cyan
Write-Host "============================================`n" -ForegroundColor Cyan

$mlServicePath = "d:\Programming\WEB DEVELOPMENT\PROJECTS\React projects\DermaScan\ml_service"

# Check if model file exists
$modelPath = Join-Path $mlServicePath "models\skin_disease_model.h5"
$classNamesPath = Join-Path $mlServicePath "models\class_names.json"

Write-Host "Training Status:" -ForegroundColor Yellow
Write-Host ""

if (Test-Path $modelPath) {
    $modelFile = Get-Item $modelPath
    Write-Host "  [SUCCESS] Model trained successfully!" -ForegroundColor Green
    Write-Host "  Model file: $modelPath" -ForegroundColor White
    Write-Host "  Size: $([math]::Round($modelFile.Length / 1MB, 2)) MB" -ForegroundColor White
    Write-Host "  Created: $($modelFile.CreationTime)" -ForegroundColor White
    Write-Host ""
} else {
    Write-Host "  [PENDING] Model training in progress..." -ForegroundColor Yellow
    Write-Host "  Expected location: $modelPath" -ForegroundColor White
    Write-Host ""
    Write-Host "  Training typically takes 30-60 minutes depending on your hardware." -ForegroundColor Gray
    Write-Host "  The model is learning to classify 23 different skin diseases." -ForegroundColor Gray
    Write-Host ""
}

if (Test-Path $classNamesPath) {
    Write-Host "  [OK] Class names saved" -ForegroundColor Green
    Write-Host "  Location: $classNamesPath" -ForegroundColor White
} else {
    Write-Host "  [PENDING] Class names file not yet created" -ForegroundColor Yellow
}

Write-Host ""
Write-Host "============================================" -ForegroundColor Cyan
Write-Host "  Training Progress Tips:" -ForegroundColor Yellow
Write-Host "============================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "  • Check the terminal for live training output" -ForegroundColor White
Write-Host "  • Each epoch shows loss and accuracy metrics" -ForegroundColor White
Write-Host "  • Training runs for 30 epochs total" -ForegroundColor White
Write-Host "  • Model auto-saves when training completes" -ForegroundColor White
Write-Host ""
Write-Host "Run this script again to check updated status." -ForegroundColor Gray
Write-Host ""
