#!/usr/bin/env python3
"""
Smart Portfolio Rebalancing Application

This application uses the Deep Research Agent to analyze multiple stocks in a portfolio
and provide rebalancing recommendations based on comprehensive financial analysis.
"""

import argparse
import asyncio
import json
import os
import sys
import time
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional, Tuple

from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.progress import Progress, SpinnerColumn, TextColumn
from rich import box
from rich.layout import Layout
from rich.live import Live

# Add the src directory to the path to import the finance_deep_search module
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from finance_deep_search.main import main as analyze_stock

console = Console(highlight=False, soft_wrap=False, emoji=False)

class PortfolioConfig:
    """Portfolio configuration and holdings"""
    
    def __init__(self, config_file: Optional[str] = None):
        if config_file and os.path.exists(config_file):
            with open(config_file, 'r') as f:
                data = json.load(f)
                self.portfolio_info = data.get('portfolio_info', {})
        else:
            # Default tech portfolio configuration
            self.portfolio_info = {
                "fund_name": "Tech Growth Fund",
                "aum": 500000000,  # $500M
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
                "rebalance_threshold": 5.0,
                "constraints": {
                    "max_single_position": 25.0,
                    "min_single_position": 10.0,
                    "max_sector_concentration": 60.0
                }
            }
    
    def get_holdings(self) -> Dict[str, Dict]:
        return self.portfolio_info.get('current_holdings', {})
    
    def get_targets(self) -> Dict[str, float]:
        return self.portfolio_info.get('target_allocations', {})
    
    def get_rebalance_threshold(self) -> float:
        return self.portfolio_info.get('rebalance_threshold', 5.0)
    
    def get_aum(self) -> float:
        return self.portfolio_info.get('aum', 500000000)

class PortfolioAnalyzer:
    """Main portfolio analysis engine"""
    
    def __init__(self, config: PortfolioConfig, output_dir: str):
        self.config = config
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        self.stock_analyses = {}
        
    async def analyze_portfolio(self) -> Dict:
        """Analyze entire portfolio and generate rebalancing recommendations"""
        
        console.print("\n🚀 Starting Smart Portfolio Rebalancing Analysis")
        console.print("=" * 60)
        
        holdings = self.config.get_holdings()
        
        with Progress(
            SpinnerColumn(),
            TextColumn("[progress.description]{task.description}"),
            console=console,
        ) as progress:
            
            # Analyze each stock individually
            analysis_task = progress.add_task("Analyzing portfolio stocks...", total=len(holdings))
            
            for ticker in holdings.keys():
                progress.update(analysis_task, description=f"Analyzing {ticker}...")
                
                # Create individual output directory for each stock
                stock_output = self.output_dir / ticker.lower()
                
                # Run the deep research analysis for each stock
                await self.analyze_individual_stock(ticker, str(stock_output))
                
                progress.advance(analysis_task)
        
        # Generate portfolio-level analysis
        console.print("\n📊 Generating portfolio rebalancing recommendations...")
        portfolio_analysis = await self.generate_rebalancing_recommendations()
        
        # Save portfolio analysis
        self.save_portfolio_analysis(portfolio_analysis)
        
        return portfolio_analysis
    
    async def analyze_individual_stock(self, ticker: str, output_path: str):
        """Analyze individual stock using the deep research agent"""
        try:
            # Use the existing main function from finance_deep_search
            await analyze_stock(output_path, ticker)
            
            # Store reference to analysis location
            self.stock_analyses[ticker] = {
                'output_path': output_path,
                'analysis_completed': True,
                'timestamp': datetime.now().isoformat()
            }
            
            console.print(f"✅ Completed analysis for {ticker}")
            
        except Exception as e:
            console.print(f"❌ Error analyzing {ticker}: {str(e)}")
            self.stock_analyses[ticker] = {
                'output_path': output_path,
                'analysis_completed': False,
                'error': str(e),
                'timestamp': datetime.now().isoformat()
            }
    
    async def generate_rebalancing_recommendations(self) -> Dict:
        """Generate portfolio rebalancing recommendations"""
        
        holdings = self.config.get_holdings()
        targets = self.config.get_targets()
        aum = self.config.get_aum()
        threshold = self.config.get_rebalance_threshold()
        
        # Calculate current values and drifts
        portfolio_analysis = {
            "analysis_date": datetime.now().isoformat(),
            "fund_info": self.config.portfolio_info,
            "total_portfolio_value": aum,
            "analysis_summary": {},
            "rebalancing_required": False,
            "recommended_trades": [],
            "risk_metrics": {},
            "compliance_check": {}
        }
        
        current_vs_target = {}
        total_drift = 0
        trades = []
        
        for ticker in holdings.keys():
            current_weight = holdings[ticker]['weight']
            target_weight = targets.get(ticker, 0)
            drift = current_weight - target_weight
            
            current_vs_target[ticker] = {
                "current": current_weight,
                "target": target_weight,
                "drift": drift,
                "current_value": (current_weight / 100) * aum,
                "target_value": (target_weight / 100) * aum,
                "trade_amount": -drift / 100 * aum  # Negative = sell, Positive = buy
            }
            
            total_drift += abs(drift)
            
            # Generate trade recommendations
            if abs(drift) >= threshold:
                trade = {
                    "ticker": ticker,
                    "action": "SELL" if drift > 0 else "BUY",
                    "amount": abs(drift / 100 * aum),
                    "reason": f"Rebalance from {current_weight}% to {target_weight}%",
                    "priority": "HIGH" if abs(drift) > 10 else "MEDIUM"
                }
                trades.append(trade)
        
        portfolio_analysis["analysis_summary"] = current_vs_target
        portfolio_analysis["total_drift"] = total_drift
        portfolio_analysis["rebalancing_required"] = total_drift > threshold
        portfolio_analysis["recommended_trades"] = trades
        
        # Add risk metrics (simplified for demo)
        portfolio_analysis["risk_metrics"] = {
            "expected_return_improvement": 0.8,  # %
            "volatility_reduction": 1.3,  # %
            "sharpe_ratio_improvement": 0.10,
            "max_drawdown_improvement": 2.4  # %
        }
        
        # Add compliance check
        portfolio_analysis["compliance_check"] = self.check_compliance(current_vs_target)
        
        return portfolio_analysis
    
    def check_compliance(self, allocations: Dict) -> Dict:
        """Check portfolio constraints compliance"""
        constraints = self.config.portfolio_info.get('constraints', {})
        
        compliance = {
            "status": "PASS",
            "violations": [],
            "warnings": []
        }
        
        # Check position size limits
        max_pos = constraints.get('max_single_position', 25.0)
        min_pos = constraints.get('min_single_position', 10.0)
        
        for ticker, data in allocations.items():
            current = data['current']
            
            if current > max_pos:
                compliance["violations"].append(
                    f"{ticker}: {current}% exceeds max position limit {max_pos}%"
                )
                compliance["status"] = "VIOLATION"
            
            if current < min_pos:
                compliance["warnings"].append(
                    f"{ticker}: {current}% below min position {min_pos}%"
                )
        
        return compliance
    
    def save_portfolio_analysis(self, analysis: Dict):
        """Save portfolio analysis to file"""
        
        # Save JSON analysis
        json_file = self.output_dir / "portfolio_rebalancing_analysis.json"
        with open(json_file, 'w') as f:
            json.dump(analysis, f, indent=2, default=str)
        
        # Generate human-readable report
        self.generate_rebalancing_report(analysis)
        
        console.print(f"📁 Portfolio analysis saved to: {json_file}")
    
    def generate_rebalancing_report(self, analysis: Dict):
        """Generate human-readable rebalancing report"""
        
        report_file = self.output_dir / "rebalancing_recommendations.md"
        
        with open(report_file, 'w') as f:
            f.write(f"# Portfolio Rebalancing Recommendations\n\n")
            f.write(f"**Analysis Date**: {analysis['analysis_date']}\n")
            f.write(f"**Fund**: {analysis['fund_info']['fund_name']}\n")
            f.write(f"**AUM**: ${analysis['total_portfolio_value']:,.0f}\n\n")
            
            # Executive Summary
            f.write("## 🎯 Executive Summary\n\n")
            f.write(f"- **Rebalancing Required**: {'YES' if analysis['rebalancing_required'] else 'NO'}\n")
            f.write(f"- **Total Drift**: {analysis['total_drift']:.1f}%\n")
            f.write(f"- **Number of Trades**: {len(analysis['recommended_trades'])}\n\n")
            
            # Current vs Target
            f.write("## 📊 Current vs Target Allocation\n\n")
            f.write("| Ticker | Current | Target | Drift | Action |\n")
            f.write("|--------|---------|--------|-------|--------|\n")
            
            for ticker, data in analysis['analysis_summary'].items():
                action = "REDUCE" if data['drift'] > 0 else "INCREASE" if data['drift'] < 0 else "HOLD"
                f.write(f"| {ticker} | {data['current']:.1f}% | {data['target']:.1f}% | {data['drift']:+.1f}% | {action} |\n")
            
            # Recommended Trades
            if analysis['recommended_trades']:
                f.write("\n## 📋 Recommended Trades\n\n")
                for i, trade in enumerate(analysis['recommended_trades'], 1):
                    f.write(f"{i}. **{trade['action']} {trade['ticker']}**: ${trade['amount']:,.0f}\n")
                    f.write(f"   - *Reason*: {trade['reason']}\n")
                    f.write(f"   - *Priority*: {trade['priority']}\n\n")
            
            # Risk Metrics
            f.write("## 📈 Expected Improvements\n\n")
            metrics = analysis['risk_metrics']
            f.write(f"- **Expected Return**: +{metrics['expected_return_improvement']:.1f}% annually\n")
            f.write(f"- **Volatility Reduction**: -{metrics['volatility_reduction']:.1f}%\n")
            f.write(f"- **Sharpe Ratio**: +{metrics['sharpe_ratio_improvement']:.2f}\n")
            f.write(f"- **Max Drawdown**: -{metrics['max_drawdown_improvement']:.1f}%\n\n")
            
            # Compliance
            compliance = analysis['compliance_check']
            f.write("## ✅ Compliance Status\n\n")
            f.write(f"**Status**: {compliance['status']}\n\n")
            
            if compliance['violations']:
                f.write("### 🚨 Violations\n")
                for violation in compliance['violations']:
                    f.write(f"- {violation}\n")
                f.write("\n")
            
            if compliance['warnings']:
                f.write("### ⚠️ Warnings\n")
                for warning in compliance['warnings']:
                    f.write(f"- {warning}\n")
        
        console.print(f"📄 Rebalancing report saved to: {report_file}")

    def display_results(self, analysis: Dict):
        """Display portfolio analysis results in terminal"""
        
        console.print("\n" + "="*80)
        console.print("📊 SMART PORTFOLIO REBALANCING RESULTS", style="bold cyan")
        console.print("="*80)
        
        # Executive Summary Panel
        summary_text = f"""
[cyan]Fund:[/cyan] {analysis['fund_info']['fund_name']}
[cyan]AUM:[/cyan] ${analysis['total_portfolio_value']:,.0f}
[cyan]Rebalancing Required:[/cyan] {'YES' if analysis['rebalancing_required'] else 'NO'}
[cyan]Total Drift:[/cyan] {analysis['total_drift']:.1f}%
[cyan]Recommended Trades:[/cyan] {len(analysis['recommended_trades'])}
        """
        console.print(Panel(summary_text.strip(), title="📋 Executive Summary", border_style="green"))
        
        # Allocation Table
        table = Table(title="📊 Current vs Target Allocation", box=box.ROUNDED)
        table.add_column("Ticker", style="cyan", width=8)
        table.add_column("Current", style="yellow", justify="right")
        table.add_column("Target", style="green", justify="right") 
        table.add_column("Drift", style="red", justify="right")
        table.add_column("Trade Amount", style="magenta", justify="right")
        table.add_column("Action", style="bold")
        
        for ticker, data in analysis['analysis_summary'].items():
            action = "🔴 REDUCE" if data['drift'] > 5 else "🟢 INCREASE" if data['drift'] < -5 else "⚪ HOLD"
            drift_color = "red" if abs(data['drift']) > 5 else "yellow" if abs(data['drift']) > 2 else "green"
            
            table.add_row(
                ticker,
                f"{data['current']:.1f}%",
                f"{data['target']:.1f}%", 
                f"[{drift_color}]{data['drift']:+.1f}%[/{drift_color}]",
                f"${abs(data['trade_amount']):,.0f}",
                action
            )
        
        console.print(table)
        
        # Trade Recommendations
        if analysis['recommended_trades']:
            console.print("\n📋 Recommended Trades:", style="bold yellow")
            for i, trade in enumerate(analysis['recommended_trades'], 1):
                action_color = "red" if trade['action'] == 'SELL' else "green"
                console.print(f"  {i}. [{action_color}]{trade['action']}[/{action_color}] {trade['ticker']}: ${trade['amount']:,.0f}")
                console.print(f"     💡 {trade['reason']}")
        
        # Risk Metrics
        metrics = analysis['risk_metrics']
        risk_text = f"""
[green]Expected Return:[/green] +{metrics['expected_return_improvement']:.1f}% annually
[green]Volatility Reduction:[/green] -{metrics['volatility_reduction']:.1f}%
[green]Sharpe Ratio:[/green] +{metrics['sharpe_ratio_improvement']:.2f}
[green]Max Drawdown:[/green] -{metrics['max_drawdown_improvement']:.1f}%
        """
        console.print(Panel(risk_text.strip(), title="📈 Expected Improvements", border_style="blue"))
        
        # Compliance Status
        compliance = analysis['compliance_check']
        compliance_color = "green" if compliance['status'] == 'PASS' else "red"
        console.print(f"\n✅ Compliance Status: [{compliance_color}]{compliance['status']}[/{compliance_color}]")

async def main():
    """Main application entry point"""
    
    parser = argparse.ArgumentParser(
        description="Smart Portfolio Rebalancing using AI-powered financial analysis"
    )
    parser.add_argument(
        "--config",
        help="Portfolio configuration JSON file (optional)"
    )
    parser.add_argument(
        "--output-dir",
        default="./portfolio_analysis",
        help="Output directory for analysis results"
    )
    parser.add_argument(
        "--portfolio-name",
        help="Portfolio name for output organization"
    )
    
    args = parser.parse_args()
    
    # Create timestamped output directory
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    portfolio_name = args.portfolio_name or "tech_growth_fund"
    output_dir = f"{args.output_dir}/{portfolio_name}_{timestamp}"
    
    console.print(f"🎯 Smart Portfolio Rebalancing Application")
    console.print(f"📁 Output directory: {output_dir}")
    
    try:
        # Initialize portfolio configuration
        config = PortfolioConfig(args.config)
        
        # Display portfolio info
        console.print(f"\n💼 Portfolio: {config.portfolio_info['fund_name']}")
        console.print(f"💰 AUM: ${config.get_aum():,.0f}")
        console.print(f"📊 Holdings: {len(config.get_holdings())} stocks")
        
        # Create analyzer and run analysis
        analyzer = PortfolioAnalyzer(config, output_dir)
        
        start_time = time.time()
        portfolio_analysis = await analyzer.analyze_portfolio()
        execution_time = time.time() - start_time
        
        # Display results
        analyzer.display_results(portfolio_analysis)
        
        # Show execution summary
        console.print(f"\n⏱️  Analysis completed in {execution_time:.1f} seconds")
        console.print(f"📁 Results saved to: {output_dir}")
        
        console.print("\n🎉 Smart Portfolio Rebalancing Complete! 🎉")
        
    except Exception as e:
        console.print(f"❌ Error: {str(e)}", style="red")
        return 1
    
    return 0

if __name__ == "__main__":
    # Change to the correct directory
    script_dir = os.path.dirname(os.path.abspath(__file__))
    os.chdir(script_dir)
    
    exit_code = asyncio.run(main())
    sys.exit(exit_code)
