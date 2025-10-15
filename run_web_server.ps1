#!/usr/bin/env powershell
# Smart Portfolio Rebalancing Web Server Launcher
# run_web_server.ps1

Write-Host "🚀 Smart Portfolio Rebalancing - Web Server Setup" -ForegroundColor Green
Write-Host "=" * 60

# Check Python
Write-Host "🐍 Checking Python installation..." -ForegroundColor Yellow
$pythonVersion = python --version 2>&1
if ($LASTEXITCODE -ne 0) {
    Write-Host "❌ Python not found! Please install Python 3.11+" -ForegroundColor Red
    exit 1
}
Write-Host "✅ Found: $pythonVersion" -ForegroundColor Green

# Create virtual environment
Write-Host "📦 Setting up virtual environment..." -ForegroundColor Yellow
if (!(Test-Path "web_env")) {
    python -m venv web_env
    Write-Host "✅ Virtual environment created" -ForegroundColor Green
} else {
    Write-Host "ℹ️  Virtual environment already exists" -ForegroundColor Blue
}

# Activate virtual environment
Write-Host "🔄 Activating virtual environment..." -ForegroundColor Yellow
& "web_env\Scripts\Activate.ps1"

# Install dependencies
Write-Host "📥 Installing web dependencies..." -ForegroundColor Yellow
pip install -r requirements_web.txt

if ($LASTEXITCODE -ne 0) {
    Write-Host "❌ Failed to install dependencies" -ForegroundColor Red
    exit 1
}
Write-Host "✅ Dependencies installed successfully" -ForegroundColor Green

# Check if prototype HTML exists
if (!(Test-Path "web_interface_prototype.html")) {
    Write-Host "⚠️  web_interface_prototype.html not found - creating basic version" -ForegroundColor Yellow
    @"
<!DOCTYPE html>
<html>
<head><title>Smart Portfolio Rebalancing</title></head>
<body>
<h1>🏦 Smart Portfolio Rebalancing API</h1>
<p>Web interface is loading...</p>
<p><a href="/docs">📚 API Documentation</a></p>
</body>
</html>
"@ | Out-File -FilePath "web_interface_prototype.html" -Encoding UTF8
}

# Start the web server
Write-Host "🌐 Starting web server..." -ForegroundColor Yellow
Write-Host "📊 Web Interface: http://localhost:8000" -ForegroundColor Cyan
Write-Host "📚 API Documentation: http://localhost:8000/docs" -ForegroundColor Cyan
Write-Host "🔍 Interactive API: http://localhost:8000/redoc" -ForegroundColor Cyan
Write-Host ""
Write-Host "Press Ctrl+C to stop the server" -ForegroundColor Yellow
Write-Host "=" * 60

# Run the server
try {
    python web_backend.py
} catch {
    Write-Host "❌ Server failed to start: $_" -ForegroundColor Red
    Write-Host "🔧 Check the error messages above and try again" -ForegroundColor Yellow
}

Write-Host "🛑 Server stopped" -ForegroundColor Red
