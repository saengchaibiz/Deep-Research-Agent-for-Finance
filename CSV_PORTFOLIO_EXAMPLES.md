# 📊 ตัวอย่างไฟล์ CSV สำหรับ Upload Portfolio Holdings

## 📁 ไฟล์ตัวอย่างที่สร้างแล้ว

### 1. 🏢 **sample_portfolio.csv** - พอร์ตโฟลิโอแบบครบถ้วน
```csv
Symbol,Company,Shares,Avg_Cost,Current_Price,Target_Weight,Sector,Market_Cap,Dividend_Yield
AAPL,Apple Inc,125000,150.25,175.30,20.0,Technology,2750000000000,0.44
MSFT,Microsoft Corp,85000,280.40,420.15,18.0,Technology,3120000000000,0.68
...
```

### 2. 💻 **sample_tech_portfolio.csv** - พอร์ตโฟลิโอเทคโนโลยี
```csv
Symbol,Company,Shares,Avg_Cost,Current_Price,Target_Weight,Sector
AAPL,Apple Inc,50000,145.50,175.30,25.0,Technology
MSFT,Microsoft Corp,30000,275.20,420.15,22.0,Technology
...
```

### 3. ⚖️ **sample_balanced_portfolio.csv** - พอร์ตโฟลิโอสมดุล
```csv
Symbol,Company,Shares,Avg_Cost,Target_Weight,Sector
SPY,SPDR S&P 500 ETF,50000,420.50,15.0,ETF
QQQ,Invesco QQQ Trust,25000,380.75,10.0,ETF
...
```

## 📋 รูปแบบ CSV ที่รองรับ

### ✅ **Required Columns (คอลัมน์จำเป็น)**
- **Symbol**: รหัสหุ้น (เช่น AAPL, MSFT)
- **Company**: ชื่อบริษัท (เช่น Apple Inc)
- **Shares**: จำนวนหุ้น (ตัวเลข)
- **Avg_Cost**: ราคาต้นทุนเฉลี่ย (ตัวเลข)

### 🔧 **Optional Columns (คอลัมน์เพิ่มเติม)**
- **Current_Price**: ราคาปัจจุบัน
- **Target_Weight**: สัดส่วนเป้าหมาย (%)
- **Sector**: หมวดหุ้น (เช่น Technology, Healthcare)
- **Market_Cap**: มูลค่าตลาด
- **Dividend_Yield**: อัตราผลตอบแทนเงินปันผล (%)

## 📊 รูปแบบข้อมูลในแต่ละคอลัมน์

### 1. **Symbol** (รหัสหุ้น)
```
Format: ตัวอักษรภาษาอังกฤษพิมพ์ใหญ่
Examples:
- AAPL (Apple)
- MSFT (Microsoft)  
- GOOGL (Google)
- BRK-B (Berkshire Hathaway Class B)
- SPY (S&P 500 ETF)
```

### 2. **Company** (ชื่อบริษัท)
```
Format: ข้อความ
Examples:
- Apple Inc
- Microsoft Corp
- Alphabet Inc Class A
- SPDR S&P 500 ETF
```

### 3. **Shares** (จำนวนหุ้น)
```
Format: ตัวเลขจำนวนเต็ม
Examples:
- 125000
- 50000
- 1000
```

### 4. **Avg_Cost** (ราคาต้นทุนเฉลี่ย)
```
Format: ทศนิยม 2 ตำแหน่ง
Examples:
- 150.25
- 280.40
- 95.20
```

### 5. **Current_Price** (ราคาปัจจุบัน) - Optional
```
Format: ทศนิยม 2 ตำแหน่ง
Examples:
- 175.30
- 420.15
- 140.85
Note: ถ้าไม่ใส่ ระบบจะดึงราคาจาก API อัตโนมัติ
```

### 6. **Target_Weight** (สัดส่วนเป้าหมาย) - Optional
```
Format: ทศนิยม 1 ตำแหน่ง (เปอร์เซ็นต์)
Examples:
- 20.0 (20%)
- 15.5 (15.5%)
- 8.0 (8%)
Note: ถ้าไม่ใส่ ระบบจะคำนวณ Equal Weight
```

### 7. **Sector** (หมวดหุ้น) - Optional
```
Format: ข้อความ
Standard Sectors:
- Technology
- Healthcare  
- Financials
- Consumer Discretionary
- Consumer Staples
- Energy
- Materials
- Industrials
- Utilities
- Real Estate
- Communication Services
- ETF
```

## 🔧 การใช้งานใน Web Interface

### 1. **การอัพโหลดไฟล์**
```javascript
// Web Interface รองรับ
- File formats: .csv, .xlsx, .xls
- Max file size: 10MB
- Encoding: UTF-8, UTF-8 BOM
- Delimiter: Comma (,)
```

### 2. **การตรวจสอบข้อมูล**
```
Web Interface จะตรวจสอบ:
✅ รูปแบบคอลัมน์ที่จำเป็น
✅ ความถูกต้องของตัวเลข
✅ รหัสหุ้นที่ถูกต้อง
✅ ผลรวมของ Target_Weight = 100%
⚠️  แจ้งเตือนถ้ามีข้อมูลผิดพลาด
```

### 3. **การแสดงผลหลังอัพโหลด**
```
ตารางแสดง:
- จำนวนหุ้นทั้งหมด
- มูลค่ารวม (ถ้ามี Current_Price)
- การกระจายตาม Sector
- หุ้นที่ขาดข้อมูล (สีแดง)
- ปุ่ม Edit/Remove แต่ละรายการ
```

## 📝 ตัวอย่างการใช้งาน

### Step 1: เตรียมไฟล์ CSV
```csv
Symbol,Company,Shares,Avg_Cost,Target_Weight,Sector
AAPL,Apple Inc,10000,150.00,25.0,Technology
MSFT,Microsoft Corp,8000,280.00,20.0,Technology
GOOGL,Alphabet Inc,5000,100.00,15.0,Technology
AMZN,Amazon.com Inc,3000,90.00,12.0,Consumer Discretionary
TSLA,Tesla Inc,2000,200.00,10.0,Consumer Discretionary
JPM,JPMorgan Chase,4000,150.00,8.0,Financials
JNJ,Johnson & Johnson,3000,160.00,6.0,Healthcare
PG,Procter & Gamble,2000,140.00,4.0,Consumer Staples
```

### Step 2: อัพโหลดใน Web Interface
1. ไปหน้า "📁 Upload Portfolio"
2. กรอก Portfolio Name และ AUM
3. คลิก "Browse..." และเลือกไฟล์ CSV
4. ระบบจะแสดงตารางข้อมูล
5. ตรวจสอบความถูกต้อง
6. คลิก "Save Portfolio"

### Step 3: ผลลัพธ์
```
✅ Portfolio "My Tech Portfolio" created successfully
📊 10 holdings imported
💰 Total target allocation: 100.0%
🏢 Sectors: Technology (60%), Consumer Discretionary (22%), Others (18%)
```

## ⚠️ ข้อควรระวัง

### 1. **รูปแบบไฟล์**
- ใช้ Comma (,) เป็น delimiter
- ไม่ใส่ comma ในข้อมูล (เช่น 1,000 ควรเป็น 1000)
- ใช้จุด (.) สำหรับทศนิยม ไม่ใช่ลูกน้ำ (,)

### 2. **ข้อมูลตัวเลข**
- Shares: จำนวนเต็มบวก
- Avg_Cost: ราคา > 0
- Target_Weight: 0-100%
- ผลรวม Target_Weight = 100% (ถ้าระบุ)

### 3. **รหัสหุ้น**
- ใช้รหัสที่ถูกต้องตาม Yahoo Finance
- ตัวอักษรพิมพ์ใหญ่
- สำหรับ Class shares ใส่ -A, -B (เช่น BRK-B)

---

## 📋 สรุป

✅ **3 ไฟล์ตัวอย่างพร้อมใช้งาน**  
✅ **รูปแบบ CSV ที่ถูกต้อง**  
✅ **คำอธิบายแต่ละคอลัมน์**  
✅ **ขั้นตอนการใช้งาน**  
✅ **ข้อควรระวังและคำแนะนำ**  

**ไฟล์ตัวอย่างพร้อมใช้ทดสอบ Upload ใน Web Interface แล้ว!** 📊
