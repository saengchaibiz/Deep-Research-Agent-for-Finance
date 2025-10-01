# 🏦 Deep Research Agent for Finance - Flow Diagram

## 🏗️ System Architecture Diagram

### 🎯 High-Level Architecture Overview

```mermaid
graph TB
    subgraph "🖥️ User Interface Layer"
        A[👤 User Input<br/>--ticker META<br/>--output-path ./output]
        B[📊 Real-time Dashboard<br/>Progress Monitor]
        C[📈 Results Display<br/>Reports & Analytics]
    end
    
    subgraph "🧠 AI Orchestration Layer"
        D[🎯 Deep Orchestrator<br/>Workflow Manager]
        E[🤖 Agent Factory<br/>Dynamic Agent Creation]
        F[💾 Memory System<br/>Knowledge Management]
        G[⚙️ Policy Engine<br/>Execution Control]
    end
    
    subgraph "🔌 Integration Layer"
        H[📡 MCP Protocol<br/>Model Context Protocol]
        I[🌐 Fetch Server<br/>Web Data Collection]
        J[📁 Filesystem Server<br/>File Operations]
        K[📊 Excel Server<br/>Report Generation]
    end
    
    subgraph "🔗 External Services"
        L[🏛️ SEC EDGAR<br/>Regulatory Filings]
        M[📰 Financial Media<br/>News & Analysis]
        N[📈 Earnings Calls<br/>Transcripts]
        O[🏦 Analyst Reports<br/>Street Consensus]
    end
    
    subgraph "🤖 AI Models Layer"
        P[🧠 OpenAI GPT-4<br/>Primary LLM]
        Q[🔄 Anthropic Claude<br/>Alternative LLM]
        R[🏠 Ollama Local<br/>On-premise Models]
    end
    
    subgraph "💾 Data Layer"
        S[📂 Local Storage<br/>Files & Cache]
        T[📊 Excel Output<br/>Financial Reports]
        U[📝 Research Logs<br/>Execution History]
    end
    
    A --> D
    B <--> D
    D --> C
    
    D <--> E
    D <--> F
    D <--> G
    
    D <--> H
    H <--> I
    H <--> J
    H <--> K
    
    I <--> L
    I <--> M
    I <--> N
    I <--> O
    
    D <--> P
    D <--> Q
    D <--> R
    
    K --> S
    K --> T
    D --> U
    
    style D fill:#e1f5fe,stroke:#01579b,stroke-width:3px
    style H fill:#f3e5f5,stroke:#4a148c,stroke-width:2px
    style P fill:#fff3e0,stroke:#e65100,stroke-width:2px
```

### 🏛️ Detailed Component Architecture

```mermaid
graph TB
    subgraph "🎯 Deep Orchestrator Core"
        A[🧠 Orchestrator Engine]
        A --> B[📋 Task Queue Manager]
        A --> C[🔄 Execution Controller]
        A --> D[✅ Verification Engine]
        A --> E[🔄 Replan Logic]
        
        B --> F[📊 Step Management]
        B --> G[📝 Task Dependencies]
        
        C --> H[🤖 Agent Coordination]
        C --> I[📈 Progress Tracking]
        
        D --> J[🎯 Objective Validation]
        D --> K[📊 Quality Assessment]
        
        E --> L[📋 Plan Regeneration]
        E --> M[🔄 Strategy Adjustment]
    end
    
    subgraph "💾 Memory Architecture"
        N[🧠 Memory Manager]
        N --> O[📚 Knowledge Store]
        N --> P[📊 Artifacts Cache]
        N --> Q[✅ Task Results]
        N --> R[📂 Categories]
        
        O --> S[🎯 Key-Value Pairs]
        O --> T[🔍 Confidence Scores]
        
        P --> U[📄 Documents]
        P --> V[📊 Data Structures]
        
        Q --> W[✅ Success Records]
        Q --> X[❌ Failure Logs]
    end
    
    subgraph "🤖 Agent Management"
        Y[🏭 Agent Factory]
        Y --> Z[🆕 Agent Creation]
        Y --> AA[♻️ Agent Caching]
        Y --> BB[🔄 Agent Reuse]
        
        Z --> CC[📝 Prompt Loading]
        Z --> DD[⚙️ Configuration]
        
        AA --> EE[💾 Cache Storage]
        AA --> FF[📊 Hit/Miss Tracking]
        
        BB --> GG[🎯 Task Matching]
        BB --> HH[⚡ Performance Optimization]
    end
    
    style A fill:#e3f2fd,stroke:#0d47a1,stroke-width:3px
    style N fill:#f3e5f5,stroke:#4a148c,stroke-width:3px
    style Y fill:#e8f5e8,stroke:#1b5e20,stroke-width:3px
```

### 🔌 MCP Server Architecture

```mermaid
graph TB
    subgraph "📡 MCP Protocol Stack"
        A[🔌 MCP Client]
        A --> B[📨 JSON-RPC Transport]
        A --> C[🔒 Security Layer]
        A --> D[📊 Message Router]
    end
    
    subgraph "🌐 Fetch Server"
        E[🌐 HTTP Client]
        E --> F[🔍 Web Scraper]
        E --> G[📄 Document Parser]
        E --> H[🧹 Data Cleaner]
        
        F --> I[🏛️ SEC EDGAR API]
        F --> J[📰 News Feeds]
        F --> K[📈 Financial APIs]
        
        G --> L[📄 HTML Parser]
        G --> M[📊 JSON Parser]
        G --> N[📋 PDF Extractor]
        
        H --> O[🧹 Text Sanitization]
        H --> P[📊 Data Validation]
        H --> Q[🔍 Content Filtering]
    end
    
    subgraph "📁 Filesystem Server"
        R[📁 File Manager]
        R --> S[📖 File Reader]
        R --> T[✍️ File Writer]
        R --> U[📂 Directory Manager]
        
        S --> V[📄 Text Files]
        S --> W[📊 JSON Files]
        S --> X[📋 Template Files]
        
        T --> Y[💾 Data Persistence]
        T --> Z[📝 Log Writing]
        T --> AA[📊 Report Saving]
        
        U --> BB[📂 Directory Creation]
        U --> CC[🔍 File Discovery]
        U --> DD[🗂️ Path Management]
    end
    
    subgraph "📊 Excel Server"
        EE[📊 Excel Engine]
        EE --> FF[📈 Workbook Creator]
        EE --> GG[📊 Data Formatter]
        EE --> HH[🎨 Chart Generator]
        
        FF --> II[📋 Sheet Management]
        FF --> JJ[🏗️ Template Application]
        FF --> KK[📊 Structure Creation]
        
        GG --> LL[💰 Financial Formatting]
        GG --> MM[📅 Date Formatting]
        GG --> NN[📊 Number Formatting]
        
        HH --> OO[📈 Line Charts]
        HH --> PP[📊 Bar Charts]
        HH --> QQ[🥧 Pie Charts]
    end
    
    A <--> E
    A <--> R
    A <--> EE
    
    style A fill:#e1f5fe,stroke:#01579b,stroke-width:3px
    style E fill:#e8f5e8,stroke:#1b5e20,stroke-width:2px
    style R fill:#fff3e0,stroke:#e65100,stroke-width:2px
    style EE fill:#f3e5f5,stroke:#4a148c,stroke-width:2px
```

### 🧠 AI Models Integration Architecture

```mermaid
graph TB
    subgraph "🤖 LLM Abstraction Layer"
        A[🎯 Augmented LLM Interface]
        A --> B[📊 Request Router]
        A --> C[⚙️ Model Adapter]
        A --> D[📈 Response Processor]
    end
    
    subgraph "🧠 OpenAI Integration"
        E[🔌 OpenAI Client]
        E --> F[🧠 GPT-4o Model]
        E --> G[⚡ GPT-4o-mini Model]
        E --> H[📊 Token Counter]
        E --> I[💰 Cost Tracker]
        
        F --> J[📝 Text Generation]
        F --> K[🤔 Reasoning Tasks]
        F --> L[📊 Analysis Tasks]
        
        G --> M[⚡ Fast Processing]
        G --> N[💰 Cost Optimization]
        G --> O[🔄 Bulk Operations]
    end
    
    subgraph "🎭 Anthropic Integration"
        P[🔌 Anthropic Client]
        P --> Q[🧠 Claude-3 Sonnet]
        P --> R[⚡ Claude-3 Haiku]
        P --> S[🎯 Claude-3 Opus]
        
        Q --> T[📊 Balanced Performance]
        R --> U[⚡ Speed Optimized]
        S --> V[🎯 Quality Optimized]
    end
    
    subgraph "🏠 Local Models (Ollama)"
        W[🔌 Ollama Client]
        W --> X[🦙 Llama Models]
        W --> Y[🔓 Mistral Models]
        W --> Z[🎯 Custom Models]
        
        X --> AA[🔒 Privacy Focused]
        Y --> BB[💰 Cost Effective]
        Z --> CC[🎯 Domain Specific]
    end
    
    subgraph "📊 Model Management"
        DD[🎛️ Model Selector]
        DD --> EE[📊 Performance Monitor]
        DD --> FF[💰 Cost Calculator]
        DD --> GG[⚡ Speed Optimizer]
        DD --> HH[🎯 Quality Assessor]
        
        EE --> II[📈 Latency Tracking]
        EE --> JJ[✅ Success Rate]
        EE --> KK[❌ Error Monitoring]
        
        FF --> LL[💰 Token Pricing]
        FF --> MM[📊 Usage Analytics]
        FF --> NN[💸 Budget Management]
    end
    
    A <--> E
    A <--> P
    A <--> W
    A <--> DD
    
    style A fill:#e1f5fe,stroke:#01579b,stroke-width:3px
    style E fill:#fff3e0,stroke:#e65100,stroke-width:2px
    style P fill:#e8f5e8,stroke:#1b5e20,stroke-width:2px
    style W fill:#f3e5f5,stroke:#4a148c,stroke-width:2px
    style DD fill:#ffebee,stroke:#c62828,stroke-width:2px
```

### 💾 Data Flow Architecture

```mermaid
graph LR
    subgraph "📥 Input Layer"
        A[👤 User Command]
        B[⚙️ Configuration Files]
        C[🔑 API Keys]
    end
    
    subgraph "🔄 Processing Layer"
        D[📝 Input Validation]
        E[⚙️ Config Loading]
        F[🎯 Objective Parsing]
        G[📋 Plan Generation]
    end
    
    subgraph "🧠 Intelligence Layer"
        H[🤖 AI Agents]
        I[🔍 Data Collection]
        J[📊 Analysis Engine]
        K[✅ Verification]
    end
    
    subgraph "📊 Data Sources"
        L[🏛️ SEC Filings]
        M[📰 News Sources]
        N[📈 Financial APIs]
        O[🏦 Analyst Reports]
    end
    
    subgraph "💾 Storage Layer"
        P[🧠 Memory Store]
        Q[📂 File System]
        R[♻️ Cache Layer]
        S[📝 Logs]
    end
    
    subgraph "📤 Output Layer"
        T[📊 Excel Reports]
        U[📄 Text Analysis]
        V[📈 Visualizations]
        W[📊 Dashboards]
    end
    
    A --> D
    B --> E
    C --> E
    
    D --> F
    E --> F
    F --> G
    
    G --> H
    H --> I
    I --> J
    J --> K
    
    I <--> L
    I <--> M
    I <--> N
    I <--> O
    
    H <--> P
    I --> Q
    J --> R
    K --> S
    
    K --> T
    J --> U
    J --> V
    P --> W
    
    style H fill:#e1f5fe,stroke:#01579b,stroke-width:3px
    style P fill:#f3e5f5,stroke:#4a148c,stroke-width:2px
    style T fill:#e8f5e8,stroke:#1b5e20,stroke-width:2px
```

### 🔒 Security & Configuration Architecture

```mermaid
graph TB
    subgraph "🔐 Security Layer"
        A[🔒 API Key Management]
        A --> B[🔑 Environment Variables]
        A --> C[📄 Secrets File]
        A --> D[🔐 Encryption at Rest]
        
        E[🛡️ Access Control]
        E --> F[🚫 Rate Limiting]
        E --> G[✅ Input Validation]
        E --> H[🧹 Output Sanitization]
        
        I[🔍 Audit & Logging]
        I --> J[📝 Request Logging]
        I --> K[❌ Error Tracking]
        I --> L[📊 Usage Analytics]
    end
    
    subgraph "⚙️ Configuration Management"
        M[📋 Config Hierarchy]
        M --> N[🌐 Global Config]
        M --> O[👤 User Config]
        M --> P[🎯 Task Config]
        
        Q[🔧 Dynamic Configuration]
        Q --> R[🔄 Runtime Updates]
        Q --> S[📊 Performance Tuning]
        Q --> T[🎛️ Model Selection]
        
        U[📊 Environment Management]
        U --> V[🏠 Development]
        U --> W[🧪 Testing]
        U --> X[🚀 Production]
    end
    
    subgraph "📊 Monitoring & Observability"
        Y[📈 Performance Metrics]
        Y --> Z[⏱️ Response Times]
        Y --> AA[💰 Cost Tracking]
        Y --> BB[🎯 Success Rates]
        
        CC[🔍 Health Checks]
        CC --> DD[🤖 AI Model Status]
        CC --> EE[🔌 MCP Server Health]
        CC --> FF[💾 Storage Availability]
        
        GG[🚨 Alerting System]
        GG --> HH[❌ Error Alerts]
        GG --> II[💰 Budget Alerts]
        GG --> JJ[⚡ Performance Alerts]
    end
    
    style A fill:#ffebee,stroke:#c62828,stroke-width:3px
    style M fill:#e8f5e8,stroke:#1b5e20,stroke-width:3px
    style Y fill:#e1f5fe,stroke:#01579b,stroke-width:3px
```

## 📊 Overall Application Architecture

```mermaid
graph TB
    A[🚀 Application Start] --> B[📝 Input Processing]
    B --> C[⚙️ Configuration Setup]
    C --> D[🔧 MCP Servers Initialization]
    D --> E[🎯 Deep Orchestrator Setup]
    E --> F[📋 Research Planning]
    F --> G[🔄 Execution Loop]
    G --> H[✅ Verification]
    H --> I{Objective Met?}
    I -->|No| J[🔄 Replan & Retry]
    I -->|Yes| K[📊 Excel Generation]
    K --> L[📈 Final Report]
    J --> G
    
    style A fill:#e1f5fe
    style L fill:#c8e6c9
    style I fill:#fff3e0
```

## 🔧 Detailed Component Flow

### 1. 🚀 Application Initialization

```mermaid
sequenceDiagram
    participant User
    participant MainApp
    participant Config
    participant MCPServers
    participant Orchestrator

    User->>MainApp: python main.py --ticker META --output-path ./output
    MainApp->>Config: Load mcp_agent.config.yaml
    MainApp->>Config: Load mcp_agent.secrets.yaml
    MainApp->>MCPServers: Initialize (fetch, filesystem, excel)
    MainApp->>Orchestrator: Create DeepOrchestrator
    Note over Orchestrator: Budget, Policy, Context Config
```

### 2. 🎯 Deep Orchestrator Workflow

```mermaid
graph TD
    A[🎯 Objective Input] --> B[📋 Plan Development]
    B --> C[📝 Task Queue Creation]
    C --> D[🔄 Execution Phase]
    
    D --> E[📊 Step Execution]
    E --> F[🤖 Agent Creation/Cache]
    F --> G[🔍 Task Processing]
    G --> H[💾 Memory Update]
    H --> I[📈 Progress Tracking]
    
    I --> J{Step Complete?}
    J -->|No| E
    J -->|Yes| K[✅ Verification]
    
    K --> L{Objective Met?}
    L -->|No| M[🔄 Replan]
    L -->|Yes| N[🎉 Success]
    
    M --> B
    
    style A fill:#ffebee
    style N fill:#e8f5e8
    style M fill:#fff3e0
```

### 3. 🔍 Financial Research Process

```mermaid
graph LR
    A[📊 Company Input<br/>Ticker: META] --> B[🔍 Data Collection]
    
    B --> C[📈 Historical Financials<br/>Last 3 Years + TTM]
    B --> D[🏢 Company Guidance<br/>Revenue/OpEx/CapEx]
    B --> E[🏦 Street Consensus<br/>Bank Projections]
    B --> F[💰 Tech P&L Structure<br/>Revenue Streams]
    B --> G[💸 Cash Flow & CapEx<br/>OCF, FCF Analysis]
    B --> H[📊 KPIs & Metrics<br/>DAU/MAU, ARPU]
    
    C --> I[📚 Knowledge Base]
    D --> I
    E --> I
    F --> I
    G --> I
    H --> I
    
    I --> J[🔍 Verification & Analysis]
    J --> K[📄 Research Report]
```

### 4. 🗂️ MCP Servers Integration

```mermaid
graph TB
    A[🎯 Deep Orchestrator] --> B[📡 MCP Servers]
    
    B --> C[🌐 Fetch Server<br/>Web Data Collection]
    B --> D[📁 Filesystem Server<br/>File Operations]
    B --> E[📊 Excel Server<br/>Spreadsheet Creation]
    
    C --> F[🔍 SEC EDGAR Filings]
    C --> G[📰 Financial News]
    C --> H[📈 Earnings Transcripts]
    C --> I[🏦 Analyst Reports]
    
    D --> J[📝 Report Storage]
    D --> K[📚 Template Loading]
    
    E --> L[📊 Excel Generation]
    E --> M[📈 Chart Creation]
    
    style B fill:#e3f2fd
```

### 5. 🧠 Memory & Knowledge Management

```mermaid
graph TD
    A[🔍 Data Discovery] --> B[💾 Memory System]
    
    B --> C[📊 Artifacts<br/>Research Data]
    B --> D[🧠 Knowledge Items<br/>Key Facts]
    B --> E[✅ Task Results<br/>Completion Status]
    B --> F[📂 Categories<br/>Organized Info]
    
    C --> G[📈 Token Estimation]
    D --> G
    E --> G
    F --> G
    
    G --> H[🎯 Context Management]
    H --> I[🔄 Agent Reuse]
    
    style B fill:#f3e5f5
```

### 6. 🤖 Agent Cache System

```mermaid
graph LR
    A[🎯 Task Request] --> B{🤖 Agent Exists?}
    
    B -->|Yes| C[📊 Cache Hit]
    B -->|No| D[📊 Cache Miss]
    
    C --> E[♻️ Reuse Agent]
    D --> F[🆕 Create New Agent]
    
    E --> G[✅ Execute Task]
    F --> H[💾 Cache Agent]
    H --> G
    
    G --> I[📈 Update Statistics]
    
    style C fill:#c8e6c9
    style D fill:#ffcdd2
```

### 7. 💰 Budget & Policy Management

```mermaid
graph TD
    A[⚙️ Policy Engine] --> B[💰 Budget Tracking]
    
    B --> C[🎯 Token Usage]
    B --> D[💵 Cost Monitoring]
    B --> E[⏱️ Time Limits]
    
    C --> F{Budget Exceeded?}
    D --> F
    E --> F
    
    F -->|No| G[✅ Continue Execution]
    F -->|Yes| H[🛑 Force Completion]
    
    A --> I[❌ Failure Tracking]
    I --> J{Max Failures?}
    J -->|No| G
    J -->|Yes| K[🚨 Emergency Stop]
    
    style F fill:#fff3e0
    style H fill:#ffcdd2
    style K fill:#ffebee
```

### 8. 📊 Excel Report Generation

```mermaid
sequenceDiagram
    participant Orchestrator
    participant ExcelAgent
    participant ExcelServer
    participant OutputFile

    Orchestrator->>ExcelAgent: Financial Research Data
    ExcelAgent->>ExcelAgent: Load Excel Writer Prompt
    ExcelAgent->>ExcelServer: Create Workbook
    ExcelServer->>ExcelServer: Format Financial Data
    ExcelServer->>ExcelServer: Add Charts & Analysis
    ExcelServer->>OutputFile: Save Excel File
    OutputFile-->>ExcelAgent: File Created
    ExcelAgent-->>Orchestrator: Excel Generation Complete
```

## 🎛️ Real-time Monitoring Dashboard

```mermaid
graph TB
    A[📊 Live Display] --> B[📋 Task Queue Status]
    A --> C[💰 Budget Monitor]
    A --> D[🧠 Memory Status]
    A --> E[🤖 Agent Cache]
    A --> F[⚙️ Policy Engine]
    A --> G[📈 Progress Summary]
    
    B --> H[✅ Completed Tasks]
    B --> I[▶️ Active Tasks] 
    B --> J[⏳ Pending Tasks]
    
    C --> K[🎯 Token Usage]
    C --> L[💵 Cost Tracking]
    C --> M[⏱️ Time Elapsed]
    
    style A fill:#e1f5fe
```

## 🔄 Error Handling & Recovery

```mermaid
graph TD
    A[❌ Task Failure] --> B[📊 Failure Counter]
    B --> C{Consecutive Failures?}
    
    C -->|< Max| D[🔄 Retry Task]
    C -->|= Max| E[🔄 Replan Step]
    
    E --> F{Replan Count?}
    F -->|< Max| G[📋 Generate New Plan]
    F -->|= Max| H[🛑 Emergency Stop]
    
    D --> I[▶️ Continue Execution]
    G --> I
    H --> J[📄 Partial Results]
    
    style A fill:#ffcdd2
    style H fill:#ffebee
```

## 📈 Output Generation Flow

```mermaid
graph LR
    A[✅ Research Complete] --> B[📊 Financial Data]
    B --> C[📄 Text Report]
    B --> D[📊 Excel Workbook]
    
    C --> E[📝 Investment Analysis]
    C --> F[📈 Performance Summary]
    C --> G[⚠️ Risk Assessment]
    
    D --> H[📊 Financial Tables]
    D --> I[📈 Charts & Graphs]
    D --> J[📋 KPI Dashboard]
    
    E --> K[📁 Output Directory]
    F --> K
    G --> K
    H --> K
    I --> K
    J --> K
    
    style K fill:#c8e6c9
```

## 🚀 Execution Command Flow

```bash
# Command Line Execution
python main.py --ticker META --output-path ./output --company-name "Meta Platforms Inc"

# Alternative using Make
make run-app
```

## 📋 Key Components Summary

| Component | Purpose | Output |
|-----------|---------|---------|
| 🎯 **Deep Orchestrator** | Main AI workflow management | Research coordination |
| 🌐 **Fetch Server** | Web data collection | Financial data from sources |
| 📁 **Filesystem Server** | File operations | Data storage/retrieval |
| 📊 **Excel Server** | Spreadsheet generation | Formatted financial reports |
| 🧠 **Memory System** | Knowledge management | Persistent research data |
| 🤖 **Agent Cache** | AI agent reuse | Performance optimization |
| 💰 **Budget Tracker** | Resource monitoring | Cost/token/time tracking |
| ⚙️ **Policy Engine** | Execution control | Failure handling |
