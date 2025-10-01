# 📋 Smart Portfolio Rebalancing - Pre-Run Checklist

## ✅ **ความพร้อมก่อนรัน App**

### 🔧 **System Requirements Check**

#### ✅ **Python Environment**
- [✅] Python 3.13.2 (≥ 3.10 required)
- [✅] pip 24.3.1 available

#### ⚠️ **Package Managers**
- [❌] UV package manager - **MISSING**
- [❌] NPM/Node.js - **MISSING**

#### ⚠️ **Required Dependencies**
- [❌] mcp-agent package - **NEEDS INSTALLATION**
- [❌] Rich library - **NEEDS INSTALLATION**

---

## 🔑 **Required Input Files**

### ❌ **CRITICAL MISSING FILE:**
```
mcp_agent.secrets.yaml - API Keys configuration
```

### ✅ **Available Files:**
- [✅] `mcp_agent.config.yaml` - Main configuration
- [✅] `config/portfolio_config.json` - Portfolio settings
- [✅] `smart_portfolio_rebalancing.py` - Main application
- [✅] `demo_smart_portfolio.py` - Demo script

---

## 🚀 **Installation Steps Required**

### 1. **สร้าง API Keys File**
```bash
# สร้างไฟล์ mcp_agent.secrets.yaml
echo "openai:" > mcp_agent.secrets.yaml
echo "  api_key: \"your-openai-api-key-here\"" >> mcp_agent.secrets.yaml
```

### 2. **ติดตั้ง UV Package Manager**
```powershell
# Option 1: ใช้ pip install
pip install uv

# Option 2: ดาวน์โหลดจาก GitHub
# https://github.com/astral-sh/uv/releases
```

### 3. **ติดตั้ง Node.js และ NPM**
```
ดาวน์โหลดจาก: https://nodejs.org/
เวอร์ชันแนะนำ: 18.x หรือใหม่กว่า
```

### 4. **ติดตั้ง Python Dependencies**
```bash
# ติดตั้งแพ็กเกจพื้นฐาน
pip install rich asyncio

# ติดตั้ง mcp-agent
pip install mcp-agent

# หรือใช้ uv (หลังติดตั้ง uv แล้ว)
uv add mcp-agent
uv add rich
```

### 5. **ติดตั้ง MCP Servers**
```bash
# Fetch Server
uvx install mcp-server-fetch

# Excel Server  
uvx install excel-mcp-server

# Filesystem Server (ผ่าน NPM)
npm install -g @modelcontextprotocol/server-filesystem
```

---

## 📁 **Directory Structure Check**

```
c:\VS Coding\deep-research-agent-for-finance\
├── ✅ smart_portfolio_rebalancing.py
├── ✅ demo_smart_portfolio.py  
├── ✅ mcp_agent.config.yaml
├── ❌ mcp_agent.secrets.yaml          # MISSING - CRITICAL
├── ✅ config/
│   └── ✅ portfolio_config.json
├── ✅ src/
│   └── ✅ finance_deep_search/
├── ✅ diagrams/
├── 📁 logs/                           # Will be created automatically
├── 📁 portfolio_analysis/             # Will be created automatically
└── 📁 output/                         # Will be created automatically
```

---

## 🔐 **API Keys Setup**

### **Required API Keys:**
1. **OpenAI API Key** (CRITICAL)
   - ใช้สำหรับ GPT-4o model
   - ได้รับจาก: https://platform.openai.com/api-keys
   - ค่าประมาณ: $0.01-0.03 per 1K tokens

### **Optional API Keys:**
2. **Anthropic API Key** (Optional)
   - สำหรับ Claude models
   - Alternative to OpenAI

3. **Financial Data APIs** (Optional)
   - Alpha Vantage
   - Yahoo Finance (free)
   - Bloomberg API

---

## ⚡ **Quick Setup Script**

สร้างไฟล์ setup script:

```bash
# setup.ps1
Write-Host "Setting up Smart Portfolio Rebalancing App..." -ForegroundColor Green

# 1. Install UV
pip install uv
Write-Host "✅ UV installed" -ForegroundColor Green

# 2. Install Python dependencies
pip install mcp-agent rich asyncio
Write-Host "✅ Python dependencies installed" -ForegroundColor Green

# 3. Create secrets file template
@"
# OpenAI API Configuration
openai:
  api_key: "YOUR_OPENAI_API_KEY_HERE"

# Optional: Other providers
# anthropic:
#   api_key: "YOUR_ANTHROPIC_API_KEY_HERE"

# Optional: Financial data APIs  
# alpha_vantage:
#   api_key: "YOUR_ALPHA_VANTAGE_KEY_HERE"
"@ | Out-File -FilePath "mcp_agent.secrets.yaml" -Encoding UTF8

Write-Host "✅ Created mcp_agent.secrets.yaml template" -ForegroundColor Yellow
Write-Host "⚠️  Please edit mcp_agent.secrets.yaml and add your API keys!" -ForegroundColor Red

# 4. Create directories
New-Item -ItemType Directory -Force -Path "logs", "portfolio_analysis", "output"
Write-Host "✅ Created output directories" -ForegroundColor Green

Write-Host "🎉 Setup complete! Please:" -ForegroundColor Green
Write-Host "1. Add your OpenAI API key to mcp_agent.secrets.yaml" -ForegroundColor Yellow
Write-Host "2. Install Node.js from https://nodejs.org/" -ForegroundColor Yellow  
Write-Host "3. Run: npm install -g @modelcontextprotocol/server-filesystem" -ForegroundColor Yellow
Write-Host "4. Test with: python demo_smart_portfolio.py" -ForegroundColor Yellow
```

---

## 🧪 **Testing Steps**

### **1. Demo Test (Recommended First)**
```bash
python demo_smart_portfolio.py
```
- ไม่ต้องใช้ API keys
- แสดงการทำงานของ UI
- ใช้เวลา 2-3 นาที

### **2. Configuration Test**
```bash
python -c "
import json
with open('config/portfolio_config.json', 'r') as f:
    config = json.load(f)
    print('✅ Portfolio config loaded successfully')
    print(f'Holdings: {len(config[\"portfolio_info\"][\"current_holdings\"])} stocks')
"
```

### **3. Dependencies Test**  
```bash
python -c "
try:
    from rich.console import Console
    import asyncio
    print('✅ Rich and asyncio available')
except ImportError as e:
    print(f'❌ Missing dependency: {e}')
"
```

### **4. Full App Test** (หลังติดตั้งครบ)
```bash
python smart_portfolio_rebalancing.py --portfolio-name "test_run"
```

---

## 🎯 **สถานะปัจจุบัน**

### ✅ **Ready:**
- Python environment  
- Basic file structure
- Application code
- Configuration files

### ❌ **Missing/Required:**
1. **mcp_agent.secrets.yaml** (CRITICAL)
2. **UV package manager**
3. **Node.js/NPM** 
4. **MCP dependencies**
5. **OpenAI API Key**

---

## 🚀 **Next Steps:**

1. **รัน setup script** หรือติดตั้งตาม checklist
2. **เพิ่ม OpenAI API key** ใน mcp_agent.secrets.yaml  
3. **ทดสอบด้วย demo** ก่อน (ไม่ต้องใช้ API)
4. **รัน full app** หลังติดตั้งครบ

**Estimated Setup Time:** 10-15 นาที
