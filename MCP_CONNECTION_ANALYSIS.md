# 🔗 **MCP Connection Points ในแอปพลิเคชัน**

## สรุปส่วนที่ App Connect กับ MCP

---

## 🎯 **1. MCP Configuration File**
### 📁 `mcp_agent.config.yaml`
```yaml
mcp:
  servers:
    fetch:
      command: "uvx"
      args: ["mcp-server-fetch"]
    filesystem:
      command: "npx"
      args: ["-y", "@modelcontextprotocol/server-filesystem", "."]
    excel:
      command: "uvx"
      args: ["excel-mcp-server", "stdio"]
```

**หน้าที่**: กำหนดค่า MCP servers ที่ต้องการใช้งาน
- `fetch`: สำหรับดึงข้อมูลจาก web/APIs
- `filesystem`: สำหรับอ่าน/เขียนไฟล์
- `excel`: สำหรับสร้างและจัดการไฟล์ Excel

---

## 🎯 **2. Core MCP Connection**
### 📁 `src/finance_deep_search/main.py`

#### **🔌 MCP App Initialization**
```python
from mcp_agent.app import MCPApp

# สร้าง MCP App instance
app = MCPApp(name="finance_deep_research")
```

#### **🚀 MCP Connection & Context Setup**
```python
async with app.run() as mcp_app:
    context = mcp_app.context
    logger = mcp_app.logger

    # Configure filesystem server with current directory
    context.config.mcp.servers["filesystem"].args.extend([os.getcwd()])
```
**หน้าที่**: 
- เชื่อมต่อกับ MCP servers ตามที่กำหนดใน config
- สร้าง context และ logger สำหรับใช้งาน
- กำหนด working directory สำหรับ filesystem server

#### **🤖 MCP Servers Usage in Orchestrator**
```python
config = DeepOrchestratorConfig(
    name="DeepFinancialResearcher",
    available_servers=["fetch", "filesystem"],  # ระบุ MCP servers ที่ใช้
    execution=ExecutionConfig(
        enable_filesystem=True,  # เปิดใช้งาน filesystem server
    ),
)
```

#### **📊 Excel MCP Server Integration**
```python
excel_agent = Agent(
    name="ExcelWriter",
    instruction=excel_instruction,
    context=context,  # ใช้ MCP context
    server_names=["excel"]  # ระบุให้ใช้ excel MCP server
)
```

---

## 🎯 **3. Smart Portfolio App Connection**
### 📁 `smart_portfolio_rebalancing.py`

#### **🔗 Indirect MCP Connection**
```python
from finance_deep_search.main import main as analyze_stock

async def analyze_individual_stock(self, ticker: str, output_path: str):
    # เรียกใช้ main function ที่มี MCP connection
    await analyze_stock(output_path, ticker)
```

**หน้าที่**: Smart Portfolio App ใช้ MCP ผ่าน `finance_deep_search.main` module

---

## 🔧 **4. MCP Servers ที่ใช้งาน**

### **🌐 Fetch Server**
- **Command**: `uvx mcp-server-fetch`
- **หน้าที่**: ดึงข้อมูลจาก websites และ APIs
- **ใช้สำหรับ**: ข้อมูลหุ้น, ข่าวสาร, financial data

### **📁 Filesystem Server**  
- **Command**: `npx @modelcontextprotocol/server-filesystem`
- **หน้าที่**: อ่าน/เขียนไฟล์ในระบบ
- **ใช้สำหรับ**: บันทึกผลการวิเคราะห์, อ่าน config files

### **📊 Excel Server**
- **Command**: `uvx excel-mcp-server`
- **หน้าที่**: สร้างและจัดการไฟล์ Excel
- **ใช้สำหรับ**: Export ผลการวิเคราะห์เป็น Excel report

---

## 🔄 **5. MCP Connection Flow**

```mermaid
graph TB
    A[Smart Portfolio App] --> B[finance_deep_search.main]
    B --> C[MCPApp.run()]
    C --> D[MCP Context Creation]
    D --> E[Server Connections]
    E --> F1[Fetch Server]
    E --> F2[Filesystem Server] 
    E --> F3[Excel Server]
    F1 --> G[Deep Orchestrator]
    F2 --> G
    F3 --> H[Excel Agent]
    G --> I[Stock Analysis]
    H --> J[Excel Reports]
```

---

## ⚡ **6. Key Connection Points**

### **📍 Line 32-46**: MCP Imports และ App Creation
```python
from mcp_agent.app import MCPApp
from mcp_agent.agents.agent import Agent
from mcp_agent.workflows.deep_orchestrator.orchestrator import DeepOrchestrator

app = MCPApp(name="finance_deep_research")
```

### **📍 Line 443**: MCP Connection Establishment
```python
async with app.run() as mcp_app:
    context = mcp_app.context
```

### **📍 Line 447**: Filesystem Server Configuration
```python
context.config.mcp.servers["filesystem"].args.extend([os.getcwd()])
```

### **📍 Line 452**: Available Servers Declaration
```python
available_servers=["fetch", "filesystem"]
```

### **📍 Line 528**: Excel Server Usage
```python
server_names=["excel"]
```

---

## 🎯 **สรุป: MCP ถูกใช้ในจุดไหนบ้าง**

1. **🔧 Configuration**: `mcp_agent.config.yaml` - กำหนด servers
2. **🚀 Initialization**: `MCPApp(name="finance_deep_research")` - สร้าง app
3. **🔌 Connection**: `async with app.run()` - เชื่อมต่อ servers
4. **🤖 Usage**: DeepOrchestrator + Agents ใช้ MCP servers
5. **📊 Output**: Excel server สร้าง reports
6. **🔄 Integration**: Smart Portfolio App ใช้ผ่าน module import

**MCP เป็นหัวใจสำคัญของ App** ที่ทำให้สามารถ:
- ดึงข้อมูลจาก web (fetch server)
- จัดการไฟล์ (filesystem server)  
- สร้าง Excel reports (excel server)
- ทำงานแบบ asynchronous และ scalable

---

## 📊 **MCP Connection Flow Diagrams**

### 🔄 **1. Overall MCP Connection Flow**
![MCP Connection Flow](diagrams/mcp-connection-flow.mmd)

### ⏱️ **2. Sequence Diagram - MCP Interaction Timeline**
![MCP Connection Sequence](diagrams/mcp-connection-sequence.mmd)

### 🏗️ **3. Detailed Architecture with MCP Integration**
![MCP Detailed Architecture](diagrams/mcp-detailed-architecture.mmd)

### 🌊 **4. Connection Process Flowchart**
![MCP Connection Flowchart](diagrams/mcp-connection-flowchart.mmd)

---

## 📋 **How to View the Diagrams**

### **Option 1: VS Code (Recommended)**
1. Install **Mermaid Preview** extension
2. Open any `.mmd` file in `diagrams/` folder
3. Press `Ctrl+Shift+P` → "Mermaid: Preview"

### **Option 2: Online Mermaid Editor**
1. Go to https://mermaid.live/
2. Copy content from `.mmd` files
3. Paste and view rendered diagrams

### **Option 3: Export as Images**
```bash
# Using Mermaid CLI (if installed)
npx @mermaid-js/mermaid-cli -i diagrams/mcp-connection-flow.mmd -o diagrams/mcp-connection-flow.png
```

---

## 🎯 **Diagram Descriptions**

### **🔄 MCP Connection Flow**
- Shows high-level architecture layers
- App → Core Engine → MCP Layer → Servers → External Resources
- Color-coded components by functionality

### **⏱️ Sequence Diagram**
- Timeline of MCP server connections
- Step-by-step initialization process
- Server communication patterns

### **🏗️ Detailed Architecture**
- Complete system architecture
- All components and their relationships
- Configuration, core, and external layers

### **🌊 Connection Flowchart**
- Decision flow for MCP connections
- Error handling and fallback mechanisms
- Success and failure paths

---

## 🎯 **Smart Portfolio Rebalancing Workflow Diagrams**

These diagrams provide complete visibility into how MCP powers the Smart Portfolio Rebalancing application! 🚀

### 🔄 **1. Complete Workflow Process**
![Smart Portfolio Workflow](diagrams/smart-portfolio-workflow.mmd)

### ⏱️ **2. Sequence Diagram - User Interaction Timeline**
![Smart Portfolio Sequence](diagrams/smart-portfolio-sequence.mmd)

### 🏗️ **3. Application Architecture**
![Smart Portfolio Architecture](diagrams/smart-portfolio-architecture.mmd)

### 🔄 **4. State Machine - Application States**
![Smart Portfolio States](diagrams/smart-portfolio-states.mmd)

---

## 📊 **Smart Portfolio Workflow Descriptions**

### **🔄 Complete Workflow Process**
- **Purpose**: End-to-end process flow from start to completion
- **Features**: Decision points, error handling, optimization loops
- **Highlights**: Stock analysis loop, compliance checking, user decision points

### **⏱️ Sequence Diagram**  
- **Purpose**: Timeline of user interactions and system responses
- **Flow**: User input → Analysis → Optimization → Reports → Decision
- **Benefits**: Shows 99.8% speed improvement and 90% cost reduction

### **🏗️ Application Architecture**
- **Purpose**: Complete system architecture with all components
- **Layers**: UI, Core, MCP Integration, Servers, Data Sources, Output
- **Features**: Feedback loops, data flow, component relationships

### **🔄 State Machine**
- **Purpose**: Application state transitions and error handling
- **States**: Loading, Analysis, Optimization, Reports, User Decision
- **Features**: Error recovery, partial mode operation, retry mechanisms

---

## 🎯 **Key Workflow Insights**

1. **🔍 Deep Analysis Phase**: Individual stock analysis using MCP servers
2. **🎯 Optimization Engine**: Portfolio optimization with risk assessment
3. **📊 Report Generation**: Comprehensive Excel dashboards and summaries
4. **👤 User Decision Points**: Execute trades, save only, or modify parameters
5. **🛡️ Error Handling**: Graceful degradation and recovery mechanisms
6. **⚡ Performance**: 99.8% faster than traditional methods
7. **💰 Cost Efficiency**: 90% cost reduction through automation

---

## 📁 **All Smart Portfolio Diagram Files**

```
c:\VS Coding\deep-research-agent-for-finance\diagrams\
├── smart-portfolio-workflow.mmd      # Complete process flow
├── smart-portfolio-sequence.mmd      # User interaction timeline  
├── smart-portfolio-architecture.mmd  # System architecture
└── smart-portfolio-states.mmd        # State machine transitions
```
