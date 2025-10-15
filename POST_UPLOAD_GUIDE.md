# 🎯 คู่มือการใช้งาน Web Interface - ขั้นตอนหลัง Upload CSV

## ✅ สิ่งที่เกิดขึ้นหลัง Upload ไฟล์ `sample_balanced_portfolio.csv`

### 📊 **ผลลัพธ์การ Upload:**
```json
{
  "success": true,
  "holdings": [
    {
      "symbol": "SPY",
      "company_name": "SPDR S&P 500 ETF", 
      "shares": 50000,
      "average_cost": 420.5,
      "target_weight": 15.0,
      "sector": "ETF"
    },
    {
      "symbol": "AAPL",
      "company_name": "Apple Inc",
      "shares": 15000, 
      "average_cost": 150.25,
      "target_weight": 8.0,
      "sector": "Technology"
    }
    // ... 13 holdings total
  ],
  "total_positions": 13,
  "message": "Successfully parsed 13 holdings from sample_balanced_portfolio.csv"
}
```

---

## 🔄 **ขั้นตอนต่อไปหลัง Upload**

### **Step 1: ✅ ตรวจสอบข้อมูลที่ Upload**
หลัง Upload แล้ว ใน Web Interface จะแสดง:
- ✅ ตารางข้อมูล 13 หุ้น
- ✅ ผลรวม Target Weight = 100%
- ✅ การกระจายตาม Sector
- ⚠️ หุ้นที่ขาดข้อมูล (ถ้ามี)

### **Step 2: 💾 สร้าง Portfolio**
```
1. กรอก Portfolio Name: "Balanced Portfolio Demo"
2. กรอก AUM: $10,000,000  
3. เลือก Currency: USD
4. เลือก Strategy: Balanced
5. เลือก Benchmark: S&P 500
6. คลิก "Save Portfolio" 
```

**✅ ผลลัพธ์:**
```
Portfolio 'Balanced Portfolio Demo' created successfully
Portfolio ID: 3cdda651-e328-46b7-ae01-b79739b4a92a
```

### **Step 3: ⚙️ ตั้งค่าการวิเคราะห์**
ไปแท็บ "Configure" และตั้งค่า:
```
🔑 API Settings:
- OpenAI API Key: sk-proj-... (ใส่ API Key ของคุณ)
- Model: gpt-4o
- Temperature: 0.7

🌐 Data Sources:
☑ Yahoo Finance (Free)
☑ SEC EDGAR (Free)  
☐ Bloomberg ($)
☐ Alpha Vantage ($)

📊 Analysis Parameters:
- Rebalance Threshold: 5%
- Risk Tolerance: Moderate
- Analysis Depth: Comprehensive
- Max Position Size: 25%
- Min Position Size: 5%
```

### **Step 4: 🚀 เริ่มการวิเคราะห์**
```
1. ไปแท็บ "Analyze"
2. เลือก Portfolio: "Balanced Portfolio Demo"
3. คลิก "Start Analysis"
```

**✅ ผลลัพธ์:**
```
Analysis started successfully
Analysis ID: d2a43c88-f541-4c22-9f4c-f54e33ff71cd
```

### **Step 5: 📊 ดู Real-time Progress**
ในแท็บ "Analyze" จะแสดง:
```
📊 Overall Progress: ████████████████████ 100%

🔍 Individual Stock Analysis:
✅ SPY - Analysis Complete (2.1s)
✅ QQQ - Analysis Complete (2.3s)  
✅ VTI - Analysis Complete (1.9s)
✅ AAPL - Analysis Complete (2.2s)
✅ MSFT - Analysis Complete (2.4s)
... และอื่นๆ

Status: COMPLETED ✅
```

### **Step 6: 📋 ดูผลลัพธ์**
ไปแท็บ "Results" จะแสดง:

#### **🎯 Executive Summary**
```
Portfolio: Balanced Portfolio Demo ($10M)
Analysis Date: October 7, 2025
Recommendation: REBALANCE REQUIRED (15% drift)
```

#### **💰 Recommended Trades**
```
🔴 SELL AAPL: -$1.5M (Overweight position) - Priority: Medium
🟢 BUY SPY: +$1.0M (Undervalued position) - Priority: High
```

#### **📈 Performance Impact**
```
Metric           Current    After Rebalance    Change
Expected Return   12.8%         13.6%         +0.8%
Volatility        18.5%         17.2%         -1.3%
Sharpe Ratio      0.69          0.79          +0.10
Max Drawdown     -24.2%        -21.8%         +2.4%
```

#### **🔍 Risk Analysis**
```
Sector Concentration:
- Technology: 65% (⚠️ High concentration)
- Healthcare: 20%
- Finance: 15%

Correlation Risk: Medium
Liquidity Risk: Low
```

---

## 🌐 **การดูผลลัพธ์ใน Web Interface**

### **📊 Dashboard (หน้าแรก)**
หลังจากวิเคราะห์เสร็จแล้ว Dashboard จะแสดง:
```
┌─────────────────────────────────────┐
│ 📊 Portfolio Dashboard              │
├─────────────────────────────────────┤
│ Active Portfolios: 1                │
│ Total AUM: $10.0M                   │
│ Analyses This Month: 1              │
│ System Uptime: 98.5%                │
│                                     │
│ 🕒 Recent Analysis Results          │
│ • Balanced Portfolio Demo - ✅ Done │
└─────────────────────────────────────┘
```

### **📋 Interactive Results**
ใน Results tab จะมี:
- 📊 **Charts**: Pie chart allocation, Performance timeline
- 📋 **Tables**: Detailed holdings, Recommended trades
- 📈 **Metrics**: Risk/return analysis
- 📥 **Export**: Download Excel report
- 📧 **Share**: Email results

---

## 🔧 **หากไม่เห็นการเปลี่ยนแปลง**

### **🔍 Troubleshooting:**

#### **1. ตรวจสอบ Web Server**
```powershell
# ตรวจสอบว่า server ยังรันอยู่หรือไม่
netstat -an | findstr :8080

# หากไม่เจอ ให้รัน server ใหม่
python -m uvicorn web_backend:app --host localhost --port 8080
```

#### **2. Refresh Browser**
```
- กด F5 หรือ Ctrl+R
- เคลียร์ cache: Ctrl+Shift+R  
- เปิด Developer Tools: F12 (ดู Console errors)
```

#### **3. ตรวจสอบข้อมูลผ่าน API**
```powershell
# ตรวจสอบ Dashboard
Invoke-RestMethod -Uri "http://localhost:8080/api/dashboard"

# ตรวจสอบ Portfolio ที่สร้าง
Invoke-RestMethod -Uri "http://localhost:8080/api/portfolio/3cdda651-e328-46b7-ae01-b79739b4a92a"
```

#### **4. ตรวจสอบ JavaScript Console**
เปิด Developer Tools (F12) และดู Console:
```javascript
// หากมี error เกี่ยวกับ CORS
Access to fetch at 'http://localhost:8080/api/...' has been blocked by CORS policy

// แก้ไข: เพิ่ม CORS headers ใน backend
```

---

## 📱 **การใช้งานต่อ**

### **🔄 การวิเคราะห์ใหม่**
```
1. แก้ไขข้อมูล Holdings
2. เปลี่ยน Analysis Parameters  
3. คลิก "Run New Analysis"
4. ดูผลลัพธ์ใหม่
```

### **📊 การเปรียบเทียบ**
```
1. สร้าง Portfolio หลายๆ อัน
2. รัน Analysis แยกกัน
3. เปรียบเทียบผลลัพธ์
4. เลือก Strategy ที่ดีที่สุด
```

### **📥 Export ข้อมูล**
```
1. คลิก "Download Excel Report"
2. ไฟล์จะดาวน์โหลดเป็น .xlsx
3. เปิดใน Excel เพื่อดูรายละเอียด
4. แชร์ผลลัพธ์กับทีม
```

---

## 🎯 **สรุป: ขั้นตอนที่สำเร็จแล้ว**

✅ **Upload CSV**: `sample_balanced_portfolio.csv` (13 holdings)  
✅ **Create Portfolio**: "Balanced Portfolio Demo" ($10M)  
✅ **Run Analysis**: Analysis ID `d2a43c88-f541-4c22-9f4c-f54e33ff71cd`  
✅ **Get Results**: Rebalance recommendations ready  
✅ **Dashboard Updated**: 1 active portfolio, 1 analysis  

**🌐 ขั้นตอนต่อไป:**
1. เปิด Web Interface: `http://localhost:8080`
2. ไปแท็บ "📋 Results" 
3. ดูคำแนะนำการ Rebalance
4. Download Excel report
5. ทำการปรับปรุง Portfolio ตามคำแนะนำ

**การ Upload และ Analysis เสร็จสมบูรณ์แล้ว!** 🚀
