# 🌐 **Internet Connection Destinations Analysis**
## Smart Portfolio Rebalancing App - URLs & IPs

---

## 🎯 **คำตอบ: App ออก Internet ไปที่ URLs/IPs ไหน**

### **📍 1. OpenAI API Endpoints**
```yaml
# Config: mcp_agent.config.yaml
openai:
  default_model: "gpt-4o-mini"

# Secrets: mcp_agent.secrets.yaml 
openai:
  api_key: "YOUR_OPENAI_API_KEY_HERE"
```


**🌐 OpenAI Endpoints:**
- **Primary**: `https://api.openai.com/v1/`
- **Chat Completions**: `https://api.openai.com/v1/chat/completions`
- **Models**: `https://api.openai.com/v1/models`
- **IP Range**: Dynamic (AWS/Azure infrastructure)

---

## 📈 **2. Financial Data Sources** 
### จาก `financial_research_agent.md`:

#### **🏛️ SEC EDGAR**
```
https://www.sec.gov/edgar/searchedgar/companysearch
```
- **Purpose**: Download 10-K, 10-Q filings
- **IP**: Resolve to SEC government servers

#### **📊 Yahoo Finance**
```
https://finance.yahoo.com/quote/{ticker}/analysis
```
- **Purpose**: Stock prices, analyst estimates
- **IP**: Yahoo/Verizon Media CDN

#### **📈 Nasdaq**
```
https://www.nasdaq.com/market-activity/stocks/{ticker}/earnings
```
- **Purpose**: Earnings estimates, market data
- **IP**: Nasdaq servers

#### **🗞️ Seeking Alpha**
```
https://seekingalpha.com/symbol/{ticker}/earnings
```
- **Purpose**: Earnings transcripts, analysis
- **IP**: Seeking Alpha CDN

#### **📰 Motley Fool**
```
https://www.fool.com/earnings/call-transcripts/
```
- **Purpose**: Earnings call transcripts
- **IP**: Motley Fool servers

---

## 🔍 **3. Search Endpoints**
### จาก Search Strategies:

#### **Google Search (Implicit)**
```
"site:sec.gov 10-K {company_name}"
"site:reuters.com {company_name} guidance revenue"
"site:nasdaq.com {ticker} earnings estimates"
```
- **Search Engine**: Google's crawled data
- **No direct API calls** to google.com

#### **Reuters**
```
Reuters.com financial pages
```
- **Purpose**: Financial news, guidance updates
- **IP**: Thomson Reuters CDN

---

## ⚙️ **4. MCP Server Configuration Locations**

### **📁 Main Config File:**
```yaml
# File: mcp_agent.config.yaml
mcp:
  servers:
    fetch:                    # 🌐 Internet-connected server
      command: "uvx"
      args: ["mcp-server-fetch"]
    filesystem:               # 📁 Local only  
      command: "npx"
      args: ["-y", "@modelcontextprotocol/server-filesystem", "."]
    excel:                    # 📊 Local only
      command: "uvx" 
      args: ["excel-mcp-server", "stdio"]
```

### **🔑 Secrets Config:**
```yaml  
# File: mcp_agent.secrets.yaml.template
openai:
  api_key: "YOUR_OPENAI_API_KEY_HERE"

# Optional APIs:
alpha_vantage:
  api_key: "YOUR_ALPHA_VANTAGE_KEY_HERE"
yahoo_finance:
  api_key: "YOUR_YAHOO_FINANCE_KEY_HERE"
bloomberg:
  api_key: "YOUR_BLOOMBERG_API_KEY_HERE"
```

### **🤖 Prompt Configuration:**
```markdown
# File: src/finance_deep_search/prompts/financial_research_agent.md
tools: Fetch, Filesystem

# Specific URLs defined in prompts
- US SEC EDGAR: https://www.sec.gov/edgar/searchedgar/companysearch
- Yahoo Finance Analysis: https://finance.yahoo.com/quote/{{ticker}}/analysis
- Nasdaq Estimates: https://www.nasdaq.com/market-activity/stocks/{{ticker}}/earnings
```

---

## 🌐 **5. Network Destination Summary**

### **🔴 Critical Internet Destinations:**
1. **OpenAI API**: `api.openai.com` (Port 443/HTTPS)
2. **SEC EDGAR**: `www.sec.gov` (Port 443/HTTPS)  
3. **Yahoo Finance**: `finance.yahoo.com` (Port 443/HTTPS)
4. **Nasdaq**: `www.nasdaq.com` (Port 443/HTTPS)

### **🟡 Optional Destinations:**
5. **Seeking Alpha**: `seekingalpha.com` (Port 443/HTTPS)
6. **Motley Fool**: `www.fool.com` (Port 443/HTTPS)
7. **Reuters**: `reuters.com` (Port 443/HTTPS)
8. **Alpha Vantage API**: `www.alphavantage.co` (if configured)

### **⚪ No Internet (Local Only):**
- **Filesystem operations**: Local disk I/O
- **Excel generation**: Local Excel processing
- **Demo script**: Local simulation

---

## 🔧 **6. Configuration Hierarchy**

### **Level 1: Core MCP Config**
```
📁 mcp_agent.config.yaml
├── mcp.servers.fetch          # Internet connectivity
├── openai.default_model       # AI model selection  
└── logger.level               # Debug logging
```

### **Level 2: Secrets Config**
```
📁 mcp_agent.secrets.yaml
├── openai.api_key            # OpenAI authentication
├── alpha_vantage.api_key     # Optional: Financial API
└── bloomberg.api_key         # Optional: Premium data
```

### **Level 3: Agent Prompts**
```
📁 src/finance_deep_search/prompts/
├── financial_research_agent.md    # URL endpoints defined
├── tools: Fetch, Filesystem       # Server selection
└── Starting Points: URLs list     # Specific destinations
```

### **Level 4: Application Code**
```
📁 src/finance_deep_search/main.py
├── available_servers=["fetch", "filesystem"]  # Server usage
├── context.config.mcp.servers                 # Runtime config
└── OpenAIAugmentedLLM                        # AI integration
```

---

## 🔍 **7. ตรวจสอบ Network Traffic**

### **วิธีดู Outbound Connections:**
```powershell
# Monitor network connections
netstat -bn | findstr "python"

# Check DNS resolutions  
nslookup api.openai.com
nslookup www.sec.gov
nslookup finance.yahoo.com
```

### **Firewall Rules Needed:**
- **Allow HTTPS (443)** to all financial domains
- **Allow OpenAI API** access
- **Optional: Proxy configuration** if corporate network

---

## 🎯 **สรุป Network Destinations**

**App จะออก Internet ไปที่:**

1. **🤖 api.openai.com** - AI processing (CRITICAL)
2. **🏛️ www.sec.gov** - SEC filings (HIGH)  
3. **📊 finance.yahoo.com** - Stock data (HIGH)
4. **📈 www.nasdaq.com** - Market data (MEDIUM)
5. **🗞️ seekingalpha.com** - News/analysis (MEDIUM)
6. **📰 www.fool.com** - Earnings transcripts (LOW)
7. **📡 reuters.com** - Financial news (LOW)

**Configuration ดูที่:**
- `mcp_agent.config.yaml` - Server setup
- `mcp_agent.secrets.yaml` - API keys  
- `financial_research_agent.md` - URL endpoints
- `main.py` - Runtime server selection

**All connections use HTTPS (Port 443) for security** 🔒
