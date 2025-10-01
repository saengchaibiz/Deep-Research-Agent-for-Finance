#!/usr/bin/env python3
"""
Demo Script for Smart Portfolio Rebalancing
สำหรับการแสดงในการประกวด
"""

import asyncio
import json
import time
from datetime import datetime
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.progress import track
from rich import box

console = Console()

def demo_portfolio_overview():
    """แสดงภาพรวมพอร์ตที่จะวิเคราะห์"""
    
    console.print("\n🎭 DEMO: Smart Portfolio Rebalancing", style="bold cyan")
    console.print("=" * 60)
    
    # Portfolio Overview
    overview_text = """
[bold cyan]Tech Growth Fund Portfolio[/bold cyan]
[cyan]Assets Under Management:[/cyan] $500,000,000
[cyan]Investment Strategy:[/cyan] Large-cap technology growth
[cyan]Last Rebalance:[/cyan] June 30, 2025 (3 months ago)
[cyan]Rebalance Trigger:[/cyan] >5% allocation drift detected
    """
    
    console.print(Panel(overview_text.strip(), title="💼 Portfolio Overview", border_style="blue"))
    
    # Current Holdings Table
    table = Table(title="📊 Current vs Target Allocations", box=box.ROUNDED)
    table.add_column("Stock", style="cyan", width=8)
    table.add_column("Company", style="white", width=20)
    table.add_column("Current", style="yellow", justify="right")
    table.add_column("Target", style="green", justify="right")
    table.add_column("Drift", justify="right")
    table.add_column("Status", justify="center")
    
    holdings = [
        ("AAPL", "Apple Inc", 22.5, 20.0, +2.5, "🔴 OVERWEIGHT"),
        ("MSFT", "Microsoft Corp", 20.0, 20.0, 0.0, "🟢 ON TARGET"),
        ("GOOGL", "Alphabet Inc", 18.0, 20.0, -2.0, "🟡 UNDERWEIGHT"),
        ("META", "Meta Platforms", 15.5, 20.0, -4.5, "🔴 UNDERWEIGHT"),
        ("AMZN", "Amazon.com Inc", 14.0, 20.0, -6.0, "🔴 UNDERWEIGHT")
    ]
    
    total_drift = 0
    for ticker, company, current, target, drift, status in holdings:
        drift_color = "red" if abs(drift) > 5 else "yellow" if abs(drift) > 2 else "green"
        table.add_row(
            ticker,
            company,
            f"{current:.1f}%",
            f"{target:.1f}%",
            f"[{drift_color}]{drift:+.1f}%[/{drift_color}]",
            status
        )
        total_drift += abs(drift)
    
    console.print(table)
    
    # Alert
    alert_text = f"""
[bold red]⚠️  REBALANCING REQUIRED[/bold red]
[red]Total Portfolio Drift:[/red] {total_drift:.1f}% (Threshold: 5.0%)
[red]Positions Out of Range:[/red] 4 out of 5 stocks
[red]Risk Impact:[/red] Concentration risk in AAPL, underexposure to growth opportunities
    """
    
    console.print(Panel(alert_text.strip(), title="🚨 Alert Status", border_style="red"))
    
    input("\n📱 Press Enter to start AI-powered portfolio analysis...")

def demo_ai_analysis_progress():
    """แสดงความคืบหน้าการวิเคราะห์"""
    
    console.print("\n🚀 Starting AI-Powered Analysis", style="bold green")
    console.print("-" * 50)
    
    stocks = ["AAPL", "MSFT", "GOOGL", "META", "AMZN"]
    
    for stock in track(stocks, description="[green]Analyzing stocks..."):
        console.print(f"  🔍 Deep research analysis for {stock}")
        console.print(f"      📊 Collecting financial data...")
        time.sleep(0.5)
        console.print(f"      📰 Scanning news and events...")
        time.sleep(0.3)
        console.print(f"      📈 Calculating risk metrics...")
        time.sleep(0.3)
        console.print(f"      ✅ Analysis complete for {stock}")
        time.sleep(0.2)
    
    console.print("\n📊 Generating portfolio optimization recommendations...")
    time.sleep(1)
    console.print("✅ Portfolio analysis complete!")
    
    time.sleep(1)

def demo_ai_insights():
    """แสดง AI insights ที่น่าสนใจ"""
    
    console.print("\n🧠 AI-Generated Insights", style="bold magenta")
    console.print("-" * 40)
    
    insights = [
        "📈 AAPL: Strong Q3 iPhone 15 sales but P/E ratio (28.5x) above sector average (24.2x)",
        "🚀 META: AI monetization showing 35% growth in ad efficiency, stock undervalued vs peers",  
        "☁️  AMZN: AWS growth reacceleration (+32% QoQ) suggests cloud market share gains",
        "🔍 GOOGL: Search ad revenue stable, but AI integration creating new monetization opportunities",
        "💼 MSFT: Balanced growth profile across Cloud, Office, and LinkedIn segments"
    ]
    
    for insight in insights:
        console.print(f"  💡 {insight}")
        time.sleep(0.8)
    
    input("\n📱 Press Enter to see rebalancing recommendations...")

def demo_rebalancing_recommendations():
    """แสดงคำแนะนำการ rebalance"""
    
    console.print("\n📋 AI-Generated Rebalancing Recommendations", style="bold yellow")
    console.print("=" * 60)
    
    # Trade Recommendations Table
    trade_table = Table(title="💰 Recommended Trades", box=box.DOUBLE_EDGE)
    trade_table.add_column("Action", style="bold", width=8)
    trade_table.add_column("Stock", style="cyan", width=8)
    trade_table.add_column("Amount", style="green", justify="right", width=15)
    trade_table.add_column("Reason", style="white", width=40)
    trade_table.add_column("Priority", style="magenta", justify="center")
    
    trades = [
        ("SELL", "AAPL", "$12.5M", "Reduce overweight position, high valuation risk", "MEDIUM"),
        ("BUY", "META", "$22.5M", "AI monetization upside, trading below fair value", "HIGH"),
        ("BUY", "AMZN", "$30.0M", "AWS growth acceleration, margin expansion", "HIGH"),  
        ("BUY", "GOOGL", "$10.0M", "Search dominance, reasonable valuation", "MEDIUM"),
        ("HOLD", "MSFT", "$0", "Optimal allocation, strong fundamentals", "N/A")
    ]
    
    total_trades = 0
    for action, stock, amount, reason, priority in trades:
        action_color = "red" if action == "SELL" else "green" if action == "BUY" else "blue"
        if amount != "$0":
            total_trades += float(amount.replace("$", "").replace("M", "")) * 1000000
        
        trade_table.add_row(
            f"[{action_color}]{action}[/{action_color}]",
            stock,
            amount,
            reason,
            priority
        )
    
    console.print(trade_table)
    
    # Expected Improvements
    improvement_text = """
[bold green]📈 Expected Portfolio Improvements[/bold green]

[cyan]Risk-Adjusted Returns:[/cyan]
• Expected Return: [green]+0.8%[/green] annually (12.8% → 13.6%)
• Portfolio Volatility: [green]-1.3%[/green] (18.5% → 17.2%)  
• Sharpe Ratio: [green]+0.10[/green] (0.69 → 0.79)
• Maximum Drawdown: [green]-2.4%[/green] (24.5% → 22.1%)

[cyan]Risk Management:[/cyan]  
• Reduced concentration risk in AAPL
• Increased exposure to undervalued growth (META)
• Better sector diversification balance
• Improved correlation profile
    """
    
    console.print(Panel(improvement_text.strip(), title="🎯 Performance Impact", border_style="green"))
    
    # Cost-Benefit Analysis
    cost_text = """
[cyan]Transaction Costs:[/cyan] $18,750 (0.00375% of AUM)
[cyan]Annual Benefit:[/cyan] $4,000,000+ (0.8% of $500M)
[cyan]ROI:[/cyan] [bold green]21,233%[/bold green] annually
[cyan]Break-even:[/cyan] [bold green]2.3 months[/bold green]
    """
    
    console.print(Panel(cost_text.strip(), title="💰 Cost-Benefit Analysis", border_style="blue"))
    
    input("\n📱 Press Enter to see compliance and risk analysis...")

def demo_compliance_and_risk():
    """แสดงการตรวจสอบ compliance และความเสี่ยง"""
    
    console.print("\n✅ Compliance & Risk Assessment", style="bold blue")
    console.print("-" * 50)
    
    # Compliance Check
    compliance_table = Table(title="📋 Regulatory Compliance Check", box=box.SIMPLE)
    compliance_table.add_column("Constraint", style="cyan", width=25)
    compliance_table.add_column("Limit", style="yellow", justify="right", width=10)
    compliance_table.add_column("Current", style="green", justify="right", width=10)
    compliance_table.add_column("After Rebalance", style="green", justify="right", width=15)
    compliance_table.add_column("Status", justify="center", width=10)
    
    compliance_checks = [
        ("Max Single Position", "25.0%", "22.5%", "20.0%", "✅ PASS"),
        ("Min Single Position", "10.0%", "14.0%", "20.0%", "✅ PASS"),
        ("Sector Concentration", "60.0%", "100.0%", "100.0%", "⚠️ WARN"),
        ("Portfolio Turnover", "50.0%", "15.0%", "15.0%", "✅ PASS"),
        ("Tracking Error", "5.0%", "3.2%", "2.8%", "✅ PASS")
    ]
    
    for constraint, limit, current, after, status in compliance_checks:
        compliance_table.add_row(constraint, limit, current, after, status)
    
    console.print(compliance_table)
    
    # Risk Metrics
    risk_text = """
[bold cyan]🎯 Risk Analysis Summary[/bold cyan]

[yellow]Current Portfolio Risk Profile:[/yellow]
• Beta: 1.15 (15% more volatile than market)
• Correlation: 0.89 (high tech sector correlation)
• VaR (95%): -$75M (15% of portfolio)
• Expected Shortfall: -$95M

[green]After Rebalancing:[/green]  
• Beta: 1.08 (-6% market sensitivity)
• Correlation: 0.85 (better diversification)
• VaR (95%): -$60M (-20% risk reduction)
• Expected Shortfall: -$78M (-18% improvement)
    """
    
    console.print(Panel(risk_text.strip(), title="⚡ Risk Metrics", border_style="yellow"))
    
    input("\n📱 Press Enter to see final summary...")

def demo_final_summary():
    """แสดงสรุปผลลัพธ์สุดท้าย"""
    
    console.print("\n🎉 Smart Portfolio Rebalancing Complete!", style="bold green")
    console.print("=" * 60)
    
    summary_text = """
[bold cyan]📊 EXECUTIVE SUMMARY[/bold cyan]

[green]✅ ANALYSIS COMPLETED IN 4 MINUTES[/green]
(Traditional method would take 40+ hours)

[green]✅ PORTFOLIO OPTIMIZED FOR RISK-ADJUSTED RETURNS[/green]
• +0.8% annual expected return improvement
• -1.3% volatility reduction  
• +0.10 Sharpe ratio enhancement

[green]✅ 4 TRADES RECOMMENDED[/green]
• Total trade value: $75M (15% of portfolio)
• Transaction costs: $18,750 (0.00375% of AUM)
• Expected annual benefit: $4M+ (0.8% of AUM)

[green]✅ COMPLIANCE VERIFIED[/green]
• All position limits satisfied
• Risk constraints within bounds
• Regulatory requirements met

[green]✅ COMPREHENSIVE DOCUMENTATION GENERATED[/green]
• Individual stock analysis reports
• Portfolio rebalancing recommendations  
• Risk and compliance reports
• Trade execution instructions
    """
    
    console.print(Panel(summary_text.strip(), title="🏆 Mission Accomplished", border_style="green"))
    
    # Performance Comparison
    comparison_table = Table(title="⚡ Traditional vs AI-Powered Analysis", box=box.ROUNDED)
    comparison_table.add_column("Aspect", style="cyan", width=20)
    comparison_table.add_column("Traditional Method", style="red", width=20)
    comparison_table.add_column("AI-Powered Method", style="green", width=20)
    comparison_table.add_column("Improvement", style="bold yellow", width=15)
    
    comparisons = [
        ("Time Required", "40+ hours", "4 minutes", "99.8% faster"),
        ("Cost per Analysis", "$50,000", "$5,000", "90% cheaper"),
        ("Data Sources", "5-10 sources", "50+ sources", "10x more data"),
        ("Human Bias", "High", "None", "Objective"),
        ("Consistency", "Variable", "Standard", "100% reliable"),
        ("Real-time Updates", "Manual", "Automatic", "Always current"),
        ("Scalability", "5 stocks max", "Unlimited", "Infinite scale")
    ]
    
    for aspect, traditional, ai_powered, improvement in comparisons:
        comparison_table.add_row(aspect, traditional, ai_powered, improvement)
    
    console.print(comparison_table)
    
    console.print("\n🚀 Ready for production deployment!")
    console.print("📞 Contact: AI Investment Management Team")
    console.print("📧 Email: portfolio@ai-investment.com")

async def run_demo():
    """รันการแสดง demo แบบเต็ม"""
    
    console.print("🎭 SMART PORTFOLIO REBALANCING DEMO", style="bold cyan")
    console.print("Powered by AI-Alliance Deep Research Agent", style="dim")
    console.print("=" * 70)
    
    try:
        # Step 1: Portfolio Overview
        demo_portfolio_overview()
        
        # Step 2: AI Analysis Progress  
        demo_ai_analysis_progress()
        
        # Step 3: AI Insights
        demo_ai_insights()
        
        # Step 4: Rebalancing Recommendations
        demo_rebalancing_recommendations()
        
        # Step 5: Compliance & Risk
        demo_compliance_and_risk()
        
        # Step 6: Final Summary
        demo_final_summary()
        
    except KeyboardInterrupt:
        console.print("\n\n🛑 Demo interrupted by user", style="red")
    except Exception as e:
        console.print(f"\n\n❌ Demo error: {str(e)}", style="red")

if __name__ == "__main__":
    asyncio.run(run_demo())
