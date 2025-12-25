# DermaScan - Complete Setup Verification Script
# Run this after installation to verify everything is configured correctly

Write-Host "============================================================" -ForegroundColor Cyan
Write-Host "DermaScan - Setup Verification" -ForegroundColor Cyan
Write-Host "============================================================" -ForegroundColor Cyan
Write-Host ""

$allPassed = $true

# Function to check if command exists
function Test-Command {
    param($Command)
    try {
        Get-Command $Command -ErrorAction Stop | Out-Null
        return $true
    } catch {
        return $false
    }
}

# Function to check if directory exists
function Test-Directory {
    param($Path)
    return Test-Path -Path $Path -PathType Container
}

# Function to check if file exists
function Test-File {
    param($Path)
    return Test-Path -Path $Path -PathType Leaf
}

# 1. Check Node.js
Write-Host "Checking Node.js..." -ForegroundColor Yellow
if (Test-Command "node") {
    $nodeVersion = node --version
    Write-Host "  Node.js version: $nodeVersion" -ForegroundColor Green
} else {
    Write-Host "  Node.js NOT FOUND" -ForegroundColor Red
    Write-Host "  Install from: https://nodejs.org/" -ForegroundColor Yellow
    $allPassed = $false
}

# 2. Check npm
Write-Host "Checking npm..." -ForegroundColor Yellow
if (Test-Command "npm") {
    $npmVersion = npm --version
    Write-Host "  npm version: $npmVersion" -ForegroundColor Green
} else {
    Write-Host "  npm NOT FOUND" -ForegroundColor Red
    $allPassed = $false
}

# 3. Check Python
Write-Host "Checking Python..." -ForegroundColor Yellow
if (Test-Command "python") {
    $pythonVersion = python --version
    Write-Host "  Python version: $pythonVersion" -ForegroundColor Green
} else {
    Write-Host "  Python NOT FOUND" -ForegroundColor Red
    Write-Host "  Install from: https://www.python.org/" -ForegroundColor Yellow
    $allPassed = $false
}

# 4. Check MongoDB
Write-Host "Checking MongoDB..." -ForegroundColor Yellow
if (Test-Command "mongod") {
    Write-Host "  MongoDB installed locally" -ForegroundColor Green
} else {
    Write-Host "  MongoDB NOT FOUND locally" -ForegroundColor Yellow
    Write-Host "  You can use MongoDB Atlas instead" -ForegroundColor Yellow
}

Write-Host ""
Write-Host "============================================================" -ForegroundColor Cyan
Write-Host "Checking Project Structure" -ForegroundColor Cyan
Write-Host "============================================================" -ForegroundColor Cyan
Write-Host ""

# 5. Check directories
$directories = @(
    "client",
    "client\src",
    "client\src\components",
    "client\src\pages",
    "server",
    "server\src",
    "server\src\controllers",
    "server\src\models",
    "server\src\routes",
    "server\src\middleware",
    "ml_service",
    "ml_service\models",
    "ml_service\utils",
    "dataset",
    "dataset\train",
    "dataset\test"
)

Write-Host "Checking directories..." -ForegroundColor Yellow
foreach ($dir in $directories) {
    if (Test-Directory $dir) {
        Write-Host "  $dir - OK" -ForegroundColor Green
    } else {
        Write-Host "  $dir - MISSING" -ForegroundColor Red
        $allPassed = $false
    }
}

Write-Host ""
Write-Host "============================================================" -ForegroundColor Cyan
Write-Host "Checking Configuration Files" -ForegroundColor Cyan
Write-Host "============================================================" -ForegroundColor Cyan
Write-Host ""

# 6. Check package.json files
Write-Host "Checking package.json files..." -ForegroundColor Yellow
if (Test-File "client\package.json") {
    Write-Host "  client\package.json - OK" -ForegroundColor Green
} else {
    Write-Host "  client\package.json - MISSING" -ForegroundColor Red
    $allPassed = $false
}

if (Test-File "server\package.json") {
    Write-Host "  server\package.json - OK" -ForegroundColor Green
} else {
    Write-Host "  server\package.json - MISSING" -ForegroundColor Red
    $allPassed = $false
}

# 7. Check .env files
Write-Host ""
Write-Host "Checking .env files..." -ForegroundColor Yellow

if (Test-File "client\.env") {
    Write-Host "  client\.env - OK" -ForegroundColor Green
} else {
    if (Test-File "client\.env.example") {
        Write-Host "  client\.env - NOT FOUND (but .env.example exists)" -ForegroundColor Yellow
        Write-Host "  Run: Copy-Item client\.env.example client\.env" -ForegroundColor Yellow
    } else {
        Write-Host "  client\.env - MISSING" -ForegroundColor Red
        $allPassed = $false
    }
}

if (Test-File "server\.env") {
    Write-Host "  server\.env - OK" -ForegroundColor Green
} else {
    if (Test-File "server\.env.example") {
        Write-Host "  server\.env - NOT FOUND (but .env.example exists)" -ForegroundColor Yellow
        Write-Host "  Run: Copy-Item server\.env.example server\.env" -ForegroundColor Yellow
    } else {
        Write-Host "  server\.env - MISSING" -ForegroundColor Red
        $allPassed = $false
    }
}

if (Test-File "ml_service\.env") {
    Write-Host "  ml_service\.env - OK" -ForegroundColor Green
} else {
    if (Test-File "ml_service\.env.example") {
        Write-Host "  ml_service\.env - NOT FOUND (but .env.example exists)" -ForegroundColor Yellow
        Write-Host "  Run: Copy-Item ml_service\.env.example ml_service\.env" -ForegroundColor Yellow
    } else {
        Write-Host "  ml_service\.env - MISSING" -ForegroundColor Red
        $allPassed = $false
    }
}

# 8. Check node_modules
Write-Host ""
Write-Host "Checking dependencies..." -ForegroundColor Yellow

if (Test-Directory "client\node_modules") {
    Write-Host "  client\node_modules - OK" -ForegroundColor Green
} else {
    Write-Host "  client\node_modules - NOT FOUND" -ForegroundColor Yellow
    Write-Host "  Run: cd client; npm install" -ForegroundColor Yellow
}

if (Test-Directory "server\node_modules") {
    Write-Host "  server\node_modules - OK" -ForegroundColor Green
} else {
    Write-Host "  server\node_modules - NOT FOUND" -ForegroundColor Yellow
    Write-Host "  Run: cd server; npm install" -ForegroundColor Yellow
}

if (Test-Directory "ml_service\venv") {
    Write-Host "  ml_service\venv - OK" -ForegroundColor Green
} else {
    Write-Host "  ml_service\venv - NOT FOUND" -ForegroundColor Yellow
    Write-Host "  Run: cd ml_service; python -m venv venv; .\venv\Scripts\Activate.ps1; pip install -r requirements.txt" -ForegroundColor Yellow
}

# 9. Check ML model
Write-Host ""
Write-Host "Checking ML model..." -ForegroundColor Yellow
if (Test-File "ml_service\models\skin_disease_model.h5") {
    $modelSize = (Get-Item "ml_service\models\skin_disease_model.h5").Length / 1MB
    Write-Host "  Model file found ($([math]::Round($modelSize, 2)) MB)" -ForegroundColor Green
} else {
    Write-Host "  Model file NOT FOUND" -ForegroundColor Yellow
    Write-Host "  Train the model: cd ml_service; .\venv\Scripts\Activate.ps1; python train_model.py" -ForegroundColor Yellow
}

# 10. Check dataset
Write-Host ""
Write-Host "Checking dataset..." -ForegroundColor Yellow
if (Test-Directory "dataset\train") {
    $trainClasses = (Get-ChildItem "dataset\train" -Directory).Count
    Write-Host "  Train dataset: $trainClasses classes" -ForegroundColor Green
} else {
    Write-Host "  Train dataset - NOT FOUND" -ForegroundColor Red
    $allPassed = $false
}

if (Test-Directory "dataset\test") {
    $testClasses = (Get-ChildItem "dataset\test" -Directory).Count
    Write-Host "  Test dataset: $testClasses classes" -ForegroundColor Green
} else {
    Write-Host "  Test dataset - NOT FOUND" -ForegroundColor Red
    $allPassed = $false
}

# Summary
Write-Host ""
Write-Host "============================================================" -ForegroundColor Cyan
Write-Host "Setup Summary" -ForegroundColor Cyan
Write-Host "============================================================" -ForegroundColor Cyan
Write-Host ""

if ($allPassed) {
    Write-Host "All critical checks passed!" -ForegroundColor Green
    Write-Host ""
    Write-Host "Next steps:" -ForegroundColor Yellow
    Write-Host "  1. Make sure .env files are configured with your settings" -ForegroundColor White
    Write-Host "  2. Install dependencies if not already done" -ForegroundColor White
    Write-Host "  3. Train the ML model if not already done" -ForegroundColor White
    Write-Host "  4. Start all services using: .\start_all.ps1" -ForegroundColor White
} else {
    Write-Host "Some checks failed. Please fix the issues above." -ForegroundColor Red
}

Write-Host ""
Write-Host "============================================================" -ForegroundColor Cyan
Write-Host ""
