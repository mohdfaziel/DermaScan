# DermaScan - Quick Start Training Script
Write-Host "`n============================================" -ForegroundColor Cyan
Write-Host "   DermaScan Model Training" -ForegroundColor Cyan
Write-Host "============================================`n" -ForegroundColor Cyan

Write-Host "🚀 Starting model training in a new window..." -ForegroundColor Yellow
Write-Host ""
Write-Host "The training will run in a separate PowerShell window." -ForegroundColor White
Write-Host "DO NOT close that window until training completes!" -ForegroundColor Red
Write-Host ""
Write-Host "Training Details:" -ForegroundColor Yellow
Write-Host "  • Duration: 30-60 minutes" -ForegroundColor White
Write-Host "  • Epochs: 30" -ForegroundColor White
Write-Host "  • Dataset: 15,556 training images" -ForegroundColor White
Write-Host "  • Output: ml_service/models/skin_disease_model.h5" -ForegroundColor White
Write-Host ""

$scriptBlock = {
    Set-Location "d:\Programming\WEB DEVELOPMENT\PROJECTS\React projects\DermaScan\ml_service"
    .\venv\Scripts\Activate.ps1
    python train_model.py
    Write-Host "`n`nTraining completed! Press any key to close this window..." -ForegroundColor Green
    $null = $Host.UI.RawUI.ReadKey('NoEcho,IncludeKeyDown')
}

Start-Process powershell -ArgumentList "-NoExit", "-Command", "& {$scriptBlock}"

Write-Host "✅ Training window opened!" -ForegroundColor Green
Write-Host ""
Write-Host "Monitor progress in the new window." -ForegroundColor Gray
Write-Host "Run .\check_training_status.ps1 to check completion status." -ForegroundColor Gray
Write-Host ""
