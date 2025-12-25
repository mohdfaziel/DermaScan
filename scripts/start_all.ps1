# DermaScan - Start All Services (Windows PowerShell)

Write-Host "==================================" -ForegroundColor Cyan
Write-Host "Starting DermaScan Services" -ForegroundColor Cyan
Write-Host "==================================" -ForegroundColor Cyan
Write-Host ""

# Get project root
$projectRoot = Split-Path -Parent $PSScriptRoot

# Function to check if port is in use
function Test-Port {
    param($Port)
    $connection = Get-NetTCPConnection -LocalPort $Port -ErrorAction SilentlyContinue
    return $connection -ne $null
}

# Check if all ports are available
Write-Host "Checking ports..." -ForegroundColor Yellow

if (Test-Port 3000) {
    Write-Host "[WARN] Port 3000 is already in use!" -ForegroundColor Red
    exit 1
}
if (Test-Port 5000) {
    Write-Host "[WARN] Port 5000 is already in use!" -ForegroundColor Red
    exit 1
}
if (Test-Port 8000) {
    Write-Host "[WARN] Port 8000 is already in use!" -ForegroundColor Red
    exit 1
}

Write-Host "[OK] All ports available" -ForegroundColor Green
Write-Host ""

# Start Backend Server
Write-Host "Starting Backend Server..." -ForegroundColor Yellow
$backendCmd = "Set-Location '$projectRoot\server'; npm start"
Start-Process powershell -ArgumentList "-NoExit", "-Command", $backendCmd

Start-Sleep -Seconds 3

# Start ML Service
Write-Host "Starting ML Service..." -ForegroundColor Yellow
$mlCmd = "Set-Location '$projectRoot\ml_service'; .\venv\Scripts\Activate.ps1; uvicorn app:app --host 0.0.0.0 --port 8000 --reload"
Start-Process powershell -ArgumentList "-NoExit", "-Command", $mlCmd

Start-Sleep -Seconds 3

# Start Frontend
Write-Host "Starting Frontend..." -ForegroundColor Yellow
$frontendCmd = "Set-Location '$projectRoot\client'; npm start"
Start-Process powershell -ArgumentList "-NoExit", "-Command", $frontendCmd

Write-Host ""
Write-Host "==================================" -ForegroundColor Green
Write-Host "[SUCCESS] All Services Started!" -ForegroundColor Green
Write-Host "==================================" -ForegroundColor Green
Write-Host "Frontend: http://localhost:3000" -ForegroundColor Cyan
Write-Host "Backend: http://localhost:5000" -ForegroundColor Cyan
Write-Host "ML Service: http://localhost:8000" -ForegroundColor Cyan
Write-Host "==================================" -ForegroundColor Green
Write-Host ""
Write-Host "Close the terminal windows to stop services" -ForegroundColor Yellow
