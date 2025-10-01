# 📊 Deep Research Agent Architecture Diagrams

This directory contains Mermaid diagram files for the Deep Research Agent for Finance application.

## 🎨 How to Generate Images

### Method 1: Online Mermaid Live Editor (Recommended)
1. Go to [mermaid.live](https://mermaid.live)
2. Copy the content from any `.mmd` file
3. Paste it in the editor
4. Click "Download PNG/SVG" to export

### Method 2: VS Code Extensions
With the installed Mermaid extensions:
1. Open any `.mmd` file in VS Code
2. Use Command Palette (Ctrl+Shift+P)
3. Run "Mermaid Editor: Preview"
4. Right-click on preview → "Save as Image"

### Method 3: Mermaid CLI (if Node.js available)
```bash
# Install Mermaid CLI
npm install -g @mermaid-js/mermaid-cli

# Generate PNG images
mmdc -i 01-overall-architecture.mmd -o 01-overall-architecture.png
mmdc -i 02-detailed-architecture.mmd -o 02-detailed-architecture.png
mmdc -i 03-orchestrator-workflow.mmd -o 03-orchestrator-workflow.png
mmdc -i 04-initialization-sequence.mmd -o 04-initialization-sequence.png

# Generate SVG images
mmdc -i 01-overall-architecture.mmd -o 01-overall-architecture.svg
mmdc -i 02-detailed-architecture.mmd -o 02-detailed-architecture.svg
mmdc -i 03-orchestrator-workflow.mmd -o 03-orchestrator-workflow.svg
mmdc -i 04-initialization-sequence.mmd -o 04-initialization-sequence.svg
```

### Method 4: Python Script (Alternative)
```python
import subprocess
import os

def generate_images():
    mmd_files = [
        "01-overall-architecture.mmd",
        "02-detailed-architecture.mmd", 
        "03-orchestrator-workflow.mmd",
        "04-initialization-sequence.mmd"
    ]
    
    for mmd_file in mmd_files:
        if os.path.exists(mmd_file):
            png_file = mmd_file.replace('.mmd', '.png')
            subprocess.run(['mmdc', '-i', mmd_file, '-o', png_file])
            print(f"Generated: {png_file}")

if __name__ == "__main__":
    generate_images()
```

## 📁 Diagram Files

| File | Description | Type |
|------|-------------|------|
| `01-overall-architecture.mmd` | High-level application flow | Flowchart |
| `02-detailed-architecture.mmd` | Detailed system architecture | Flowchart |
| `03-orchestrator-workflow.mmd` | Deep Orchestrator workflow | Flowchart |
| `04-initialization-sequence.mmd` | Application initialization | Sequence |

## 🎯 Recommended Image Settings

For best quality, use these settings when exporting:

- **Format**: PNG (for documents) or SVG (for presentations)
- **Resolution**: 300 DPI minimum
- **Width**: 1920px for detailed diagrams
- **Background**: White or transparent
- **Theme**: Default or custom corporate theme

## 🔧 Customization

To modify diagrams:
1. Edit the `.mmd` files directly
2. Test changes in Mermaid Live Editor
3. Regenerate images after modifications

## 📚 Mermaid Documentation

- [Mermaid Official Docs](https://mermaid.js.org/)
- [Syntax Reference](https://mermaid.js.org/intro/syntax-reference.html)
- [Live Editor](https://mermaid.live)
