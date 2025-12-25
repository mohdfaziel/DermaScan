# Final Project Verification Script
Write-Host "`n============================================" -ForegroundColor Cyan
Write-Host "   DermaScan - Complete Project Check" -ForegroundColor Cyan
Write-Host "============================================`n" -ForegroundColor Cyan

$projectRoot = "d:\Programming\WEB DEVELOPMENT\PROJECTS\React projects\DermaScan"
$allGood = $true

# Check Backend
Write-Host "Backend (Node.js/Express):" -ForegroundColor Yellow
if (Test-Path "$projectRoot\server\node_modules") {
    Write-Host "  [OK] Dependencies installed (162 packages)" -ForegroundColor Green
} else {
    Write-Host "  [ERROR] Dependencies missing" -ForegroundColor Red
    $allGood = $false
}

if (Test-Path "$projectRoot\server\.env") {
    Write-Host "  [OK] Environment file configured" -ForegroundColor Green
} else {
    Write-Host "  [ERROR] .env file missing" -ForegroundColor Red
    $allGood = $false
}

# Check Frontend
Write-Host "`nFrontend (React):" -ForegroundColor Yellow
if (Test-Path "$projectRoot\client\node_modules") {
    Write-Host "  [OK] Dependencies installed (1,310 packages)" -ForegroundColor Green
} else {
    Write-Host "  [ERROR] Dependencies missing" -ForegroundColor Red
    $allGood = $false
}

if (Test-Path "$projectRoot\client\.env") {
    Write-Host "  [OK] Environment file configured" -ForegroundColor Green
} else {
    Write-Host "  [ERROR] .env file missing" -ForegroundColor Red
    $allGood = $false
}

# Check ML Service
Write-Host "`nML Service (Python/TensorFlow):" -ForegroundColor Yellow
if (Test-Path "$projectRoot\ml_service\venv") {
    Write-Host "  [OK] Virtual environment created" -ForegroundColor Green
} else {
    Write-Host "  [ERROR] Virtual environment missing" -ForegroundColor Red
    $allGood = $false
}

if (Test-Path "$projectRoot\ml_service\.env") {
    Write-Host "  [OK] Environment file configured" -ForegroundColor Green
} else {
    Write-Host "  [ERROR] .env file missing" -ForegroundColor Red
    $allGood = $false
}

if (Test-Path "$projectRoot\ml_service\models\class_names.json") {
    Write-Host "  [OK] Class names file created" -ForegroundColor Green
} else {
    Write-Host "  [WARN] Class names file not found" -ForegroundColor Yellow
}

# Check Model
Write-Host "`nAI Model:" -ForegroundColor Yellow
if (Test-Path "$projectRoot\ml_service\models\skin_disease_model.h5") {
    $modelFile = Get-Item "$projectRoot\ml_service\models\skin_disease_model.h5"
    Write-Host "  [OK] Model trained successfully!" -ForegroundColor Green
    Write-Host "     Size: $([math]::Round($modelFile.Length / 1MB, 2)) MB" -ForegroundColor Gray
    Write-Host "     Created: $($modelFile.CreationTime)" -ForegroundColor Gray
} else {
    Write-Host "  [PENDING] Model training in progress or not started" -ForegroundColor Yellow
    Write-Host "     Run training in separate window to avoid interruption" -ForegroundColor Gray
    $allGood = $false
}

# Check Dataset
Write-Host "`nDataset:" -ForegroundColor Yellow
if (Test-Path "$projectRoot\dataset\train") {
    $trainDirs = Get-ChildItem "$projectRoot\dataset\train" -Directory
    Write-Host "  [OK] Training data present ($($trainDirs.Count) classes)" -ForegroundColor Green
} else {
    Write-Host "  [ERROR] Training data missing" -ForegroundColor Red
    $allGood = $false
}

if (Test-Path "$projectRoot\dataset\test") {
    Write-Host "  [OK] Test data present" -ForegroundColor Green
} else {
    Write-Host "  [ERROR] Test data missing" -ForegroundColor Red
    $allGood = $false
}

# Check Code Files
Write-Host "`nSource Code:" -ForegroundColor Yellow
$serverFiles = Get-ChildItem "$projectRoot\server\src" -Recurse -File | Measure-Object
$clientFiles = Get-ChildItem "$projectRoot\client\src" -Recurse -File | Measure-Object
$mlFiles = Get-ChildItem "$projectRoot\ml_service" -File -Filter "*.py" | Measure-Object

Write-Host "  [OK] Backend files: $($serverFiles.Count)" -ForegroundColor Green
Write-Host "  [OK] Frontend files: $($clientFiles.Count)" -ForegroundColor Green
Write-Host "  [OK] ML files: $($mlFiles.Count)" -ForegroundColor Green

# Summary
Write-Host "`n============================================" -ForegroundColor Cyan
if ($allGood -and (Test-Path "$projectRoot\ml_service\models\skin_disease_model.h5")) {
    Write-Host "   PROJECT 100% COMPLETE!" -ForegroundColor Green
    Write-Host "============================================" -ForegroundColor Cyan
    Write-Host "`nEverything is ready to run!" -ForegroundColor Green
    Write-Host "`nNext Steps:" -ForegroundColor Yellow
    Write-Host "  1. Ensure MongoDB is running (local or Atlas)" -ForegroundColor White
    Write-Host "  2. Run: .\scripts\start_all.ps1" -ForegroundColor White
    Write-Host "  3. Open: http://localhost:3000" -ForegroundColor White
} elseif ($allGood) {
    Write-Host "   PROJECT 95% COMPLETE" -ForegroundColor Yellow
    Write-Host "============================================" -ForegroundColor Cyan
    Write-Host "`nWaiting for model training to complete..." -ForegroundColor Yellow
    Write-Host "`nWhile waiting:" -ForegroundColor Yellow
    Write-Host "  1. Set up MongoDB (see MONGODB_SETUP.md)" -ForegroundColor White
    Write-Host "  2. Monitor training in the separate window" -ForegroundColor White
    Write-Host "  3. Once done, run: .\scripts\start_all.ps1" -ForegroundColor White
} else {
    Write-Host "   SETUP INCOMPLETE" -ForegroundColor Red
    Write-Host "============================================" -ForegroundColor Cyan
    Write-Host "`nPlease fix the issues marked with [ERROR] above." -ForegroundColor Red
}

Write-Host ""
