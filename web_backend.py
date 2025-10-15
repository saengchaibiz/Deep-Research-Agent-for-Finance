"""
Smart Portfolio Rebalancing Web Backend
FastAPI server สำหรับ Web Interface
"""

from fastapi import FastAPI, WebSocket, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse, FileResponse
from pydantic import BaseModel
from typing import List, Dict, Any, Optional
import json
import asyncio
import uuid
from datetime import datetime
import pandas as pd
import io

# Import Smart Portfolio App
try:
    from smart_portfolio_rebalancing import SmartPortfolio
except ImportError:
    print("Warning: smart_portfolio_rebalancing.py not found. Some features may not work.")
    SmartPortfolio = None

# FastAPI App
app = FastAPI(
    title="Smart Portfolio Rebalancing API",
    description="AI-Powered Portfolio Analysis & Optimization Platform",
    version="1.0.0"
)

# CORS Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Data Models
class PortfolioHolding(BaseModel):
    symbol: str
    company_name: str
    shares: float
    average_cost: float
    current_price: Optional[float] = None
    target_weight: Optional[float] = None
    sector: Optional[str] = None

class PortfolioData(BaseModel):
    name: str
    aum: float
    currency: str = "USD"
    strategy: str = "growth"
    benchmark: str = "SP500"
    holdings: List[PortfolioHolding]

class AnalysisConfig(BaseModel):
    rebalance_threshold: float = 5.0
    risk_tolerance: str = "moderate"
    analysis_depth: str = "comprehensive"
    max_position_size: float = 25.0
    min_position_size: float = 5.0

class UserSettings(BaseModel):
    openai_api_key: Optional[str] = None
    model: str = "gpt-4o"
    temperature: float = 0.7
    data_sources: Dict[str, bool] = {
        "yahoo_finance": True,
        "sec_edgar": True,
        "bloomberg": False,
        "alpha_vantage": False
    }

# In-memory storage (ในการใช้งานจริงควรใช้ Database)
portfolios: Dict[str, Dict] = {}
analysis_results: Dict[str, Dict] = {}
active_analyses: Dict[str, Dict] = {}
user_settings: UserSettings = UserSettings()

# WebSocket connections
active_connections: List[WebSocket] = []

class ConnectionManager:
    def __init__(self):
        self.active_connections: List[WebSocket] = []

    async def connect(self, websocket: WebSocket):
        await websocket.accept()
        self.active_connections.append(websocket)

    def disconnect(self, websocket: WebSocket):
        self.active_connections.remove(websocket)

    async def send_personal_message(self, message: str, websocket: WebSocket):
        await websocket.send_text(message)

    async def broadcast(self, message: str):
        for connection in self.active_connections:
            await connection.send_text(message)

manager = ConnectionManager()

# Routes

@app.get("/", response_class=HTMLResponse)
async def root():
    """หน้าแรกของ Web App"""
    try:
        with open("web_interface_prototype.html", "r", encoding="utf-8") as f:
            return HTMLResponse(content=f.read())
    except FileNotFoundError:
        return HTMLResponse(content="""
        <h1>Smart Portfolio Rebalancing API</h1>
        <p>Web interface not found. Please create web_interface_prototype.html</p>
        <p>API Documentation: <a href="/docs">/docs</a></p>
        """)

@app.get("/api/dashboard")
async def get_dashboard():
    """ข้อมูลสำหรับ Dashboard"""
    return {
        "active_portfolios": len(portfolios),
        "total_aum": sum([p.get("aum", 0) for p in portfolios.values()]),
        "analyses_this_month": len(analysis_results),
        "system_uptime": "98.5%",
        "recent_analyses": [
            {
                "name": name,
                "aum": data.get("aum", 0),
                "status": "completed" if name in analysis_results else "pending",
                "timestamp": data.get("created_at", datetime.now().isoformat())
            }
            for name, data in list(portfolios.items())[-5:]
        ]
    }

@app.post("/api/portfolio/create")
async def create_portfolio(portfolio: PortfolioData):
    """สร้างพอร์ตโฟลิโอใหม่"""
    portfolio_id = str(uuid.uuid4())
    portfolios[portfolio_id] = {
        "id": portfolio_id,
        "name": portfolio.name,
        "aum": portfolio.aum,
        "currency": portfolio.currency,
        "strategy": portfolio.strategy,
        "benchmark": portfolio.benchmark,
        "holdings": [holding.dict() for holding in portfolio.holdings],
        "created_at": datetime.now().isoformat()
    }
    
    return {
        "success": True,
        "portfolio_id": portfolio_id,
        "message": f"Portfolio '{portfolio.name}' created successfully"
    }

@app.get("/api/portfolio/{portfolio_id}")
async def get_portfolio(portfolio_id: str):
    """ดึงข้อมูลพอร์ตโฟลิโอ"""
    if portfolio_id not in portfolios:
        raise HTTPException(status_code=404, detail="Portfolio not found")
    
    return portfolios[portfolio_id]

@app.post("/api/portfolio/upload")
async def upload_portfolio_file(file: UploadFile = File(...)):
    """อัพโหลดไฟล์พอร์ตโฟลิโอ (CSV, Excel)"""
    try:
        contents = await file.read()
        
        if file.filename.endswith('.csv'):
            df = pd.read_csv(io.StringIO(contents.decode('utf-8')))
        elif file.filename.endswith(('.xlsx', '.xls')):
            df = pd.read_excel(io.BytesIO(contents))
        else:
            raise HTTPException(status_code=400, detail="Unsupported file format")
        
        # Convert DataFrame to holdings
        holdings = []
        for _, row in df.iterrows():
            holding = {
                "symbol": row.get("Symbol", ""),
                "company_name": row.get("Company", ""),
                "shares": float(row.get("Shares", 0)),
                "average_cost": float(row.get("Avg_Cost", 0)),
                "current_price": float(row.get("Current_Price", 0)) if "Current_Price" in row else None,
            }
            holdings.append(holding)
        
        return {
            "success": True,
            "holdings": holdings,
            "total_positions": len(holdings),
            "message": f"Successfully parsed {len(holdings)} holdings from {file.filename}"
        }
        
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Error processing file: {str(e)}")

@app.post("/api/analysis/start")
async def start_analysis(portfolio_id: str, config: AnalysisConfig):
    """เริ่มการวิเคราะห์พอร์ตโฟลิโอ"""
    if portfolio_id not in portfolios:
        raise HTTPException(status_code=404, detail="Portfolio not found")
    
    analysis_id = str(uuid.uuid4())
    portfolio = portfolios[portfolio_id]
    
    # สร้าง analysis task
    active_analyses[analysis_id] = {
        "id": analysis_id,
        "portfolio_id": portfolio_id,
        "status": "starting",
        "progress": 0,
        "started_at": datetime.now().isoformat(),
        "config": config.dict()
    }
    
    # เริ่ม background task
    asyncio.create_task(run_analysis(analysis_id, portfolio, config))
    
    return {
        "success": True,
        "analysis_id": analysis_id,
        "message": "Analysis started successfully"
    }

async def run_analysis(analysis_id: str, portfolio: Dict, config: AnalysisConfig):
    """รันการวิเคราะห์แบบ background"""
    try:
        # อัพเดทสถานะ
        active_analyses[analysis_id]["status"] = "analyzing"
        await manager.broadcast(json.dumps({
            "analysis_id": analysis_id,
            "status": "analyzing",
            "progress": 0,
            "message": "Starting portfolio analysis..."
        }))
        
        # จำลองการวิเคราะห์
        holdings = portfolio["holdings"]
        total_stocks = len(holdings)
        
        for i, holding in enumerate(holdings):
            # อัพเดทความคืบหน้า
            progress = int((i + 1) / total_stocks * 100)
            active_analyses[analysis_id]["progress"] = progress
            
            await manager.broadcast(json.dumps({
                "analysis_id": analysis_id,
                "status": "analyzing",
                "progress": progress,
                "message": f"Analyzing {holding['symbol']}...",
                "current_stock": holding['symbol']
            }))
            
            # จำลองเวลาในการวิเคราะห์
            await asyncio.sleep(2)
        
        # สร้างผลลัพธ์
        results = generate_mock_results(portfolio, config)
        analysis_results[analysis_id] = results
        active_analyses[analysis_id]["status"] = "completed"
        
        await manager.broadcast(json.dumps({
            "analysis_id": analysis_id,
            "status": "completed",
            "progress": 100,
            "message": "Analysis completed successfully!"
        }))
        
    except Exception as e:
        active_analyses[analysis_id]["status"] = "failed"
        active_analyses[analysis_id]["error"] = str(e)
        
        await manager.broadcast(json.dumps({
            "analysis_id": analysis_id,
            "status": "failed",
            "progress": 0,
            "message": f"Analysis failed: {str(e)}"
        }))

def generate_mock_results(portfolio: Dict, config: AnalysisConfig):
    """สร้างผลลัพธ์ตัวอย่าง"""
    holdings = portfolio["holdings"]
    
    # คำแนะนำ
    recommendations = []
    for holding in holdings[:3]:  # แค่ 3 ตัวแรก
        action = "BUY" if len(recommendations) % 2 == 0 else "SELL"
        amount = 1000000 + (len(recommendations) * 500000)
        
        recommendations.append({
            "action": action,
            "symbol": holding["symbol"],
            "amount": amount,
            "reason": f"{'Undervalued' if action == 'BUY' else 'Overweight'} position",
            "priority": "High" if len(recommendations) == 0 else "Medium"
        })
    
    return {
        "portfolio_name": portfolio["name"],
        "analysis_date": datetime.now().isoformat(),
        "recommendation": "REBALANCE_REQUIRED",
        "drift_percentage": 15.0,
        "performance_metrics": {
            "current": {
                "expected_return": 12.8,
                "volatility": 18.5,
                "sharpe_ratio": 0.69,
                "max_drawdown": -24.2
            },
            "after_rebalance": {
                "expected_return": 13.6,
                "volatility": 17.2,
                "sharpe_ratio": 0.79,
                "max_drawdown": -21.8
            }
        },
        "recommendations": recommendations,
        "risk_analysis": {
            "sector_concentration": {"Technology": 65.0, "Healthcare": 20.0, "Finance": 15.0},
            "correlation_risk": "Medium",
            "liquidity_risk": "Low"
        }
    }

@app.get("/api/analysis/{analysis_id}/status")
async def get_analysis_status(analysis_id: str):
    """ดึงสถานะการวิเคราะห์"""
    if analysis_id not in active_analyses:
        raise HTTPException(status_code=404, detail="Analysis not found")
    
    return active_analyses[analysis_id]

@app.get("/api/analysis/{analysis_id}/results")
async def get_analysis_results(analysis_id: str):
    """ดึงผลลัพธ์การวิเคราะห์"""
    if analysis_id not in analysis_results:
        raise HTTPException(status_code=404, detail="Results not found")
    
    return analysis_results[analysis_id]

@app.websocket("/ws/analysis/{analysis_id}")
async def websocket_analysis(websocket: WebSocket, analysis_id: str):
    """WebSocket สำหรับ real-time updates"""
    await manager.connect(websocket)
    try:
        while True:
            # ส่งสถานะปัจจุบัน
            if analysis_id in active_analyses:
                await websocket.send_text(json.dumps(active_analyses[analysis_id]))
            await asyncio.sleep(1)
    except Exception as e:
        print(f"WebSocket error: {e}")
    finally:
        manager.disconnect(websocket)

@app.post("/api/settings/update")
async def update_settings(settings: UserSettings):
    """อัพเดทการตั้งค่าระบบ"""
    global user_settings
    user_settings = settings
    return {"success": True, "message": "Settings updated successfully"}

@app.get("/api/settings")
async def get_settings():
    """ดึงการตั้งค่าปัจจุบัน"""
    return user_settings.dict()

@app.get("/api/export/{analysis_id}/excel")
async def export_excel(analysis_id: str):
    """ส่งออกผลลัพธ์เป็น Excel"""
    if analysis_id not in analysis_results:
        raise HTTPException(status_code=404, detail="Results not found")
    
    results = analysis_results[analysis_id]
    
    # สร้าง Excel file
    output = io.BytesIO()
    with pd.ExcelWriter(output, engine='xlsxwriter') as writer:
        # Summary sheet
        summary_df = pd.DataFrame([{
            "Portfolio": results["portfolio_name"],
            "Analysis Date": results["analysis_date"],
            "Recommendation": results["recommendation"],
            "Drift %": results["drift_percentage"]
        }])
        summary_df.to_excel(writer, sheet_name='Summary', index=False)
        
        # Recommendations sheet
        rec_df = pd.DataFrame(results["recommendations"])
        rec_df.to_excel(writer, sheet_name='Recommendations', index=False)
    
    output.seek(0)
    
    return FileResponse(
        path=None,
        filename=f"portfolio_analysis_{analysis_id}.xlsx",
        media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )

# Health check
@app.get("/api/health")
async def health_check():
    """ตรวจสอบสถานะระบบ"""
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "version": "1.0.0",
        "active_analyses": len(active_analyses),
        "total_portfolios": len(portfolios)
    }

if __name__ == "__main__":
    import uvicorn
    print("🚀 Starting Smart Portfolio Rebalancing Web Server...")
    print("📊 Web Interface: http://localhost:8000")
    print("📚 API Documentation: http://localhost:8000/docs")
    print("🔧 Admin Panel: http://localhost:8000/admin")
    
    uvicorn.run(
        app, 
        host="0.0.0.0", 
        port=8000,
        reload=True,
        log_level="info"
    )
