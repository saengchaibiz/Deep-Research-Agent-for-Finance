#!/usr/bin/env python3
"""
Generate PNG/SVG images from Mermaid diagram files
Requires: pip install playwright
"""

import os
import subprocess
import sys
from pathlib import Path

def check_mermaid_cli():
    """Check if Mermaid CLI is available"""
    try:
        result = subprocess.run(['mmdc', '--version'], capture_output=True, text=True)
        return result.returncode == 0
    except FileNotFoundError:
        return False

def check_playwright():
    """Check if Playwright is available"""
    try:
        import playwright
        return True
    except ImportError:
        return False

def install_mermaid_cli():
    """Install Mermaid CLI using npm"""
    try:
        print("Installing Mermaid CLI...")
        subprocess.run(['npm', 'install', '-g', '@mermaid-js/mermaid-cli'], check=True)
        return True
    except (subprocess.CalledProcessError, FileNotFoundError):
        print("❌ Failed to install Mermaid CLI. Make sure Node.js and npm are installed.")
        return False

def generate_with_mermaid_cli(mmd_file, output_format='png'):
    """Generate image using Mermaid CLI"""
    output_file = mmd_file.replace('.mmd', f'.{output_format}')
    
    try:
        cmd = ['mmdc', '-i', mmd_file, '-o', output_file, '--backgroundColor', 'white']
        result = subprocess.run(cmd, capture_output=True, text=True)
        
        if result.returncode == 0:
            print(f"✅ Generated: {output_file}")
            return True
        else:
            print(f"❌ Error generating {output_file}: {result.stderr}")
            return False
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

def generate_with_playwright(mmd_file, output_format='png'):
    """Generate image using Playwright (alternative method)"""
    try:
        from playwright.sync_api import sync_playwright
        
        with open(mmd_file, 'r', encoding='utf-8') as f:
            mermaid_code = f.read()
        
        html_content = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <script src="https://cdn.jsdelivr.net/npm/mermaid/dist/mermaid.min.js"></script>
        </head>
        <body>
            <div class="mermaid">
            {mermaid_code}
            </div>
            <script>
                mermaid.initialize({{startOnLoad: true, theme: 'default'}});
            </script>
        </body>
        </html>
        """
        
        output_file = mmd_file.replace('.mmd', f'.{output_format}')
        
        with sync_playwright() as p:
            browser = p.chromium.launch()
            page = browser.new_page()
            page.set_content(html_content)
            page.wait_for_timeout(3000)  # Wait for Mermaid to render
            
            if output_format == 'png':
                page.screenshot(path=output_file, full_page=True)
            elif output_format == 'pdf':
                page.pdf(path=output_file, format='A4')
            
            browser.close()
            
        print(f"✅ Generated: {output_file}")
        return True
        
    except Exception as e:
        print(f"❌ Error with Playwright: {e}")
        return False

def main():
    """Main function to generate all diagrams"""
    print("🎨 Deep Research Agent - Diagram Generator")
    print("=" * 50)
    
    # Find all .mmd files
    diagrams_dir = Path(__file__).parent
    mmd_files = list(diagrams_dir.glob("*.mmd"))
    
    if not mmd_files:
        print("❌ No .mmd files found in current directory")
        return
    
    print(f"📁 Found {len(mmd_files)} diagram files:")
    for f in mmd_files:
        print(f"  • {f.name}")
    
    # Choose generation method
    if check_mermaid_cli():
        print("\n🔧 Using Mermaid CLI...")
        method = 'cli'
    elif check_playwright():
        print("\n🔧 Using Playwright...")
        method = 'playwright'
    else:
        print("\n⚠️  Installing dependencies...")
        if install_mermaid_cli():
            method = 'cli'
        else:
            print("❌ Please install Node.js and npm, then run:")
            print("   npm install -g @mermaid-js/mermaid-cli")
            print("\nOr install Playwright:")
            print("   pip install playwright")
            print("   playwright install chromium")
            return
    
    # Generate images
    print(f"\n🎨 Generating images...")
    success_count = 0
    
    for mmd_file in mmd_files:
        print(f"\n📊 Processing {mmd_file.name}...")
        
        if method == 'cli':
            # Generate both PNG and SVG
            if generate_with_mermaid_cli(str(mmd_file), 'png'):
                success_count += 1
            if generate_with_mermaid_cli(str(mmd_file), 'svg'):
                success_count += 1
        else:
            if generate_with_playwright(str(mmd_file), 'png'):
                success_count += 1
    
    print(f"\n🎉 Generation complete! {success_count} files created.")
    print("\n📁 Generated files:")
    
    # List generated files
    for ext in ['png', 'svg', 'pdf']:
        files = list(diagrams_dir.glob(f"*.{ext}"))
        for f in files:
            print(f"  • {f.name}")

if __name__ == "__main__":
    main()
