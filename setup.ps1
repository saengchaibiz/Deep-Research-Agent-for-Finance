#!/usr/bin/env powershell
# setup.ps1 - Smart Portfolio Rebalancing Setup Script

Write-Host "🚀 Setting up Smart Portfolio Rebalancing App..." -ForegroundColor Green
Write-Host "=" * 60 -ForegroundColor Cyan

# Function to check if command exists
function Test-Command {
    param([string]$Command)
    try {
        Get-Command $Command -ErrorAction Stop
        return $true
    }
    catch {
        return $false
    }
}

# 1. Check Python version
Write-Host "`n📋 Checking Python environment..." -ForegroundColor Yellow
if (Test-Command python) {
    $pythonVersion = python --version
    Write-Host "✅ $pythonVersion" -ForegroundColor Green
} else {
    Write-Host "❌ Python not found! Please install Python 3.10+" -ForegroundColor Red
    exit 1
}

# 2. Check pip
if (Test-Command pip) {
    $pipVersion = pip --version
    Write-Host "✅ pip available" -ForegroundColor Green
} else {
    Write-Host "❌ pip not found!" -ForegroundColor Red
    exit 1
}

# 3. Install UV if not present
Write-Host "`n📦 Installing UV package manager..." -ForegroundColor Yellow
if (-not (Test-Command uv)) {
    try {
        pip install uv
        Write-Host "✅ UV installed successfully" -ForegroundColor Green
    }
    catch {
        Write-Host "⚠️  Failed to install UV, continuing with pip..." -ForegroundColor Yellow
    }
} else {
    Write-Host "✅ UV already available" -ForegroundColor Green
}

# 4. Install Python dependencies
Write-Host "`n📚 Installing Python dependencies..." -ForegroundColor Yellow

$dependencies = @(
    "rich",
    "asyncio",
    "pathlib"
)

foreach ($dep in $dependencies) {
    try {
        pip install $dep --quiet
        Write-Host "✅ $dep installed" -ForegroundColor Green
    }
    catch {
        Write-Host "⚠️  Warning: Failed to install $dep" -ForegroundColor Yellow
    }
}

# Try to install mcp-agent
Write-Host "`n🤖 Installing mcp-agent..." -ForegroundColor Yellow
try {
    pip install mcp-agent --quiet
    Write-Host "✅ mcp-agent installed successfully" -ForegroundColor Green
}
catch {
    Write-Host "⚠️  Warning: mcp-agent installation failed. You may need to install it manually." -ForegroundColor Yellow
    Write-Host "   Try: pip install mcp-agent" -ForegroundColor Gray
}

# 5. Create API keys file from template
Write-Host "`n🔐 Setting up API keys configuration..." -ForegroundColor Yellow
if (-not (Test-Path "mcp_agent.secrets.yaml")) {
    Copy-Item "mcp_agent.secrets.yaml.template" "mcp_agent.secrets.yaml"
    Write-Host "✅ Created mcp_agent.secrets.yaml from template" -ForegroundColor Green
    Write-Host "⚠️  IMPORTANT: Please edit mcp_agent.secrets.yaml and add your OpenAI API key!" -ForegroundColor Red
} else {
    Write-Host "✅ mcp_agent.secrets.yaml already exists" -ForegroundColor Green
}

# 6. Create necessary directories
Write-Host "`n📁 Creating output directories..." -ForegroundColor Yellow
$directories = @("logs", "portfolio_analysis", "output")
foreach ($dir in $directories) {
    if (-not (Test-Path $dir)) {
        New-Item -ItemType Directory -Force -Path $dir | Out-Null
        Write-Host "✅ Created $dir/" -ForegroundColor Green
    } else {
        Write-Host "✅ $dir/ already exists" -ForegroundColor Green
    }
}

# 7. Check Node.js availability
Write-Host "`n🌐 Checking Node.js environment..." -ForegroundColor Yellow
if (Test-Command node) {
    $nodeVersion = node --version
    Write-Host "✅ Node.js $nodeVersion available" -ForegroundColor Green
    
    if (Test-Command npm) {
        Write-Host "✅ NPM available" -ForegroundColor Green
        
        # Try to install filesystem server
        try {
            Write-Host "📦 Installing MCP filesystem server..." -ForegroundColor Yellow
            npm install -g @modelcontextprotocol/server-filesystem --silent
            Write-Host "✅ MCP filesystem server installed" -ForegroundColor Green
        }
        catch {
            Write-Host "⚠️  Warning: Failed to install MCP filesystem server" -ForegroundColor Yellow
        }
    }
} else {
    Write-Host "⚠️  Node.js not found. Some MCP servers may not work." -ForegroundColor Yellow
    Write-Host "   Download from: https://nodejs.org/" -ForegroundColor Gray
}

# 8. Test configuration
Write-Host "`n🧪 Testing configuration..." -ForegroundColor Yellow
try {
    $config = Get-Content "config\portfolio_config.json" | ConvertFrom-Json
    $holdings = $config.portfolio_info.current_holdings | Get-Member -MemberType NoteProperty
    Write-Host "✅ Portfolio config loaded: $($holdings.Count) stocks configured" -ForegroundColor Green
}
catch {
    Write-Host "⚠️  Warning: Portfolio config test failed" -ForegroundColor Yellow
}

# 9. Final summary
Write-Host "`n🎉 Setup Complete!" -ForegroundColor Green
Write-Host "=" * 60 -ForegroundColor Cyan

Write-Host "`n📋 Next Steps:" -ForegroundColor Yellow
Write-Host "1. 🔑 Edit mcp_agent.secrets.yaml and add your OpenAI API key" -ForegroundColor White
Write-Host "2. 🧪 Test with demo: python demo_smart_portfolio.py" -ForegroundColor White
Write-Host "3. 🚀 Run full app: python smart_portfolio_rebalancing.py" -ForegroundColor White

if (-not (Test-Command node)) {
    Write-Host "`n⚠️  Optional: Install Node.js for full MCP server support" -ForegroundColor Yellow
    Write-Host "   Download: https://nodejs.org/" -ForegroundColor Gray
}

Write-Host "`n💡 Quick Test Commands:" -ForegroundColor Cyan
Write-Host "   python demo_smart_portfolio.py                    # Demo (no API key needed)" -ForegroundColor Gray
Write-Host "   python smart_portfolio_rebalancing.py             # Full analysis" -ForegroundColor Gray
Write-Host "   python smart_portfolio_rebalancing.py --help      # Show all options" -ForegroundColor Gray

Write-Host "`n📞 Need help? Check PRE_RUN_CHECKLIST.md for details" -ForegroundColor Blue
