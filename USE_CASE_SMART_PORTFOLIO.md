# 💼 Smart Portfolio Rebalancing - Input & Output Specification

## 🎯 Use Case Overview
**Smart Portfolio Rebalancing for Asset Management** เป็นระบบที่ช่วย Fund Managers วิเคราะห์และตัดสินใจ rebalance พอร์ตการลงทุนแบบอัตโนมัติ โดยใช้ AI Agent วิเคราะห์หุ้นแต่ละตัวในพอร์ตอย่างครอบคลุม

---

## 📥 **INPUT SPECIFICATION**

### 🔧 **Primary Inputs (Required)**
```bash
# Command Structure
python main.py --ticker [STOCK_SYMBOL] --output-path [OUTPUT_DIRECTORY] --company-name [COMPANY_NAME]

# Example Portfolio Analysis
python main.py --ticker AAPL --output-path ./portfolio_analysis/Q4_2025/apple/
python main.py --ticker MSFT --output-path ./portfolio_analysis/Q4_2025/microsoft/
python main.py --ticker GOOGL --output-path ./portfolio_analysis/Q4_2025/google/
python main.py --ticker META --output-path ./portfolio_analysis/Q4_2025/meta/
python main.py --ticker AMZN --output-path ./portfolio_analysis/Q4_2025/amazon/
```

### 📊 **Input Parameters Detail**

| Parameter | Type | Description | Example |
|-----------|------|-------------|---------|
| `--ticker` | String | Stock symbol to analyze | `AAPL`, `MSFT`, `GOOGL` |
| `--output-path` | Path | Directory for output files | `./portfolio_analysis/Q4_2025/` |
| `--company-name` | String (Optional) | Full company name | `"Apple Inc"`, `"Microsoft Corp"` |

### 🎛️ **Configuration Inputs**

#### 📄 **mcp_agent.config.yaml**
```yaml
openai:
  default_model: "gpt-4o"  # AI Model selection
  
mcp:
  servers:
    fetch:      # Web data collection
      command: "uvx"
      args: ["mcp-server-fetch"]
    filesystem: # File operations
      command: "npx" 
      args: ["-y", "@modelcontextprotocol/server-filesystem", "."]
    excel:      # Report generation
      command: "uvx"
      args: ["excel-mcp-server", "stdio"]
```

#### 🔐 **mcp_agent.secrets.yaml**
```yaml
openai:
  api_key: "your-openai-api-key"
# อาจมี API keys อื่นๆ สำหรับ data sources
```

### 📋 **Portfolio Context Inputs**
```json
{
  "portfolio_info": {
    "fund_name": "Tech Growth Fund",
    "aum": "$500M",
    "benchmark": "NASDAQ-100",
    "rebalance_frequency": "Quarterly",
    "current_holdings": {
      "AAPL": {"weight": 22.5, "shares": 125000, "avg_cost": 150.25},
      "MSFT": {"weight": 20.0, "shares": 98000, "avg_cost": 285.75},
      "GOOGL": {"weight": 18.0, "shares": 45000, "avg_cost": 125.80},
      "META": {"weight": 15.5, "shares": 87000, "avg_cost": 320.45},
      "AMZN": {"weight": 14.0, "shares": 52000, "avg_cost": 145.30}
    },
    "target_allocations": {
      "AAPL": 20.0, "MSFT": 20.0, "GOOGL": 20.0, 
      "META": 20.0, "AMZN": 20.0
    },
    "rebalance_threshold": 5.0,  // Rebalance if >5% drift
    "constraints": {
      "max_single_position": 25.0,
      "min_single_position": 10.0,
      "max_sector_concentration": 60.0
    }
  }
}
```

---

## 📤 **OUTPUT SPECIFICATION**

### 📊 **Individual Stock Analysis Output**
สำหรับแต่ละหุ้น (AAPL, MSFT, etc.) จะได้:

#### 📈 **Excel Report** (`financials_[TICKER].xlsx`)
```
📊 Workbook Structure:
├── Executive Summary
├── Financial Overview (3Y + TTM)
├── Revenue Analysis
├── Profitability Metrics  
├── Cash Flow Analysis
├── Valuation Metrics
├── Risk Assessment
├── News & Events
├── Analyst Consensus
└── Investment Recommendation
```

#### 📄 **Text Research Report**
```markdown
# [COMPANY] Financial Research Report

## Executive Summary
- Current Price: $XXX.XX
- Market Cap: $X.XB  
- Recommendation: BUY/HOLD/SELL
- Target Price: $XXX.XX
- Risk Rating: LOW/MEDIUM/HIGH

## Key Findings
1. Revenue Growth: +X.X% YoY
2. Operating Margin: XX.X%
3. Free Cash Flow: $X.XB
4. Debt/Equity: X.XX
5. P/E Ratio: XX.X vs Industry XX.X

## Investment Thesis
[Detailed analysis...]

## Risk Factors
1. Competitive pressure
2. Regulatory concerns  
3. Market saturation
4. Economic headwinds

## Recommendation
Based on analysis... [detailed reasoning]
```

### 🎯 **Portfolio Consolidation Output**

#### 📊 **Portfolio Rebalancing Dashboard**
```json
{
  "portfolio_analysis": {
    "analysis_date": "2025-09-24",
    "total_portfolio_value": "$500,000,000",
    "current_vs_target_allocation": {
      "AAPL": {"current": 22.5, "target": 20.0, "drift": +2.5},
      "MSFT": {"current": 20.0, "target": 20.0, "drift": 0.0},
      "GOOGL": {"current": 18.0, "target": 20.0, "drift": -2.0},
      "META": {"current": 15.5, "target": 20.0, "drift": -4.5},
      "AMZN": {"current": 14.0, "target": 20.0, "drift": -6.0}
    },
    "rebalancing_required": true,
    "total_drift": 15.0
  }
}
```

#### 📋 **Recommended Actions**
```markdown
# Portfolio Rebalancing Recommendations - Q4 2025

## 🎯 Executive Summary
- **Rebalancing Required**: YES (Total drift: 15.0%)
- **Estimated Transaction Cost**: $125,000 (0.025% of AUM)
- **Expected Improvement**: Risk-adjusted return +0.8% annually

## 📊 Recommended Trades

### 🔴 REDUCE Positions
1. **AAPL**: Reduce by $12.5M (2.5% of portfolio)
   - Current: $112.5M (22.5%) → Target: $100M (20.0%)
   - **Reason**: Stock outperformed, now overweight
   - **Risk**: High valuation (P/E: 28.5 vs sector 24.2)

### 🟢 INCREASE Positions  
2. **META**: Increase by $22.5M (4.5% of portfolio)
   - Current: $77.5M (15.5%) → Target: $100M (20.0%)
   - **Reason**: Strong Q3 results, AI monetization progress
   - **Opportunity**: Trading at discount to growth rate

3. **AMZN**: Increase by $30M (6.0% of portfolio)
   - Current: $70M (14.0%) → Target: $100M (20.0%)  
   - **Reason**: AWS growth acceleration, improved margins
   - **Opportunity**: Cloud market expansion

4. **GOOGL**: Increase by $10M (2.0% of portfolio)
   - Current: $90M (18.0%) → Target: $100M (20.0%)
   - **Reason**: Search dominance, AI integration benefits
   - **Opportunity**: Reasonable valuation vs growth

### ⚖️ MAINTAIN Position
5. **MSFT**: No change needed
   - Current: $100M (20.0%) = Target: $100M (20.0%)
   - **Reason**: Perfectly allocated, strong fundamentals
```

#### 📈 **Risk-Return Analysis**
```markdown
## 📊 Portfolio Risk Metrics

### Current Portfolio
- **Expected Return**: 12.8% annually  
- **Volatility**: 18.5%
- **Sharpe Ratio**: 0.69
- **Max Drawdown**: -24.5%
- **Beta**: 1.15

### After Rebalancing  
- **Expected Return**: 13.6% annually (+0.8%)
- **Volatility**: 17.2% (-1.3%)  
- **Sharpe Ratio**: 0.79 (+0.10)
- **Max Drawdown**: -22.1% (-2.4%)
- **Beta**: 1.08 (-0.07)

### Improvement Summary
✅ Higher expected returns
✅ Lower portfolio risk
✅ Better risk-adjusted returns  
✅ Reduced market sensitivity
```

#### 💰 **Transaction Cost Analysis**
```markdown
## 💸 Trading Cost Breakdown

| Action | Stock | Amount | Est. Cost | Impact |
|--------|-------|--------|-----------|---------|
| SELL | AAPL | $12.5M | $3,125 | 0.00063% |
| BUY | META | $22.5M | $5,625 | 0.00113% |  
| BUY | AMZN | $30.0M | $7,500 | 0.00150% |
| BUY | GOOGL | $10.0M | $2,500 | 0.00050% |
| **TOTAL** | - | **$75M** | **$18,750** | **0.00375%** |

**Net Transaction Cost**: $18,750 (0.00375% of AUM)
**Break-even Period**: 2.3 months
**Expected Annual Benefit**: $4M+ (0.8% of $500M)
```

### 📋 **Compliance & Reporting Output**

#### 📄 **Regulatory Compliance Report**
```markdown
# Compliance Check - Portfolio Rebalancing

## ✅ Constraint Validation
- [✅] Max single position: 22.5% < 25% limit ✓
- [✅] Min single position: 14.0% > 10% limit ✓  
- [✅] Sector concentration: 100% Tech < 60% limit ⚠️
- [✅] Turnover rate: 15% < 50% annual limit ✓

## ⚠️ Alerts & Notifications
1. **Sector Concentration**: 100% Technology sector
   - **Action**: Consider diversification in next rebalance
   - **Risk**: High sector correlation during downturns

## 📋 Audit Trail
- Analysis completed: 2025-09-24 14:30:00 UTC
- Data sources: SEC EDGAR, Yahoo Finance, Bloomberg
- Model version: Deep Research Agent v1.0
- Approval required: Portfolio Manager sign-off
```

---

## 🔄 **Data Flow Summary**

```mermaid
graph LR
    A[Portfolio Holdings] --> B[AI Agent Analysis]
    C[Market Data] --> B
    D[Company Financials] --> B
    E[News & Events] --> B
    
    B --> F[Individual Stock Reports]
    B --> G[Portfolio Analysis]  
    B --> H[Rebalancing Recommendations]
    B --> I[Risk Assessment]
    B --> J[Compliance Check]
    
    F --> K[Excel Reports]
    G --> L[Dashboard]
    H --> M[Trade Instructions]
    I --> N[Risk Metrics]
    J --> O[Audit Reports]
```

## 🎯 **Business Value Outputs**

### 📊 **Quantified Benefits**
- **Time Savings**: 40 hours → 4 hours (90% reduction)
- **Cost Efficiency**: $50K research cost → $5K (90% reduction)  
- **Coverage**: Analyze 5x more opportunities
- **Accuracy**: Remove human bias, consistent methodology
- **Speed**: Real-time market response capability

### 💼 **Decision Support**
- Clear BUY/SELL/HOLD recommendations
- Risk-adjusted portfolio optimization
- Transaction cost-benefit analysis  
- Compliance validation
- Audit trail for regulators

นี่คือ complete specification ของ Input และ Output สำหรับ Smart Portfolio Rebalancing use case! 🚀💼
