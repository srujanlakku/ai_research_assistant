# AI Research Assistant

AI Research Assistant is a production-ready agentic AI system designed to analyze unstructured research content and extract meaningful insights, risks, and opportunities using structured LLM workflows.

The project is built with LangChain tool-calling agents and follows a modular, extensible architecture suitable for real-world AI systems and future expansion into advanced research automation and RAG pipelines.

---

## 🚀 Features

- Agentic AI architecture using LangChain (v0.2+)
- Tool-calling analysis agent for structured reasoning
- Modular pipeline orchestration
- Clean prompt engineering with deterministic behavior
- Extensible tool layer for research-related tasks
- LangSmith-compatible tracing and observability
- Windows-safe, Python-first, production-oriented design

---

## 🧠 Architecture Overview

```
User Query
   ↓
Pipeline Orchestrator
   ↓
Analysis Agent (Tool-Calling)
   ↓
Research Tools
   ↓
Structured Analytical Output
```

- **Orchestrator** coordinates the end-to-end flow
- **Analysis Agent** performs reasoning and decides when to call tools
- **Tools** encapsulate reusable research logic
- **LLM Layer** abstracts model configuration and runtime behavior

---

## 📁 Project Structure

```
ai_research_assistant/
├─ main.py
├─ src/
│  ├─ agents/
│  │  └─ analysis_agent.py
│  ├─ core/
│  │  └─ orchestrator.py
│  ├─ tools/
│  │  └─ extract_key_points.py
│  └─ config/
│     └─ llm.py
├─ .gitignore
├─ README.md
```

---

## ⚙️ Setup Instructions

### 1. Clone the repository

```bash
git clone https://github.com/<your-username>/ai-research-assistant.git
cd ai-research-assistant
```

### 2. Create and activate virtual environment (Windows)

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root:

```env
GOOGLE_API_KEY=your_api_key_here
LANGCHAIN_TRACING_V2=true
LANGCHAIN_API_KEY=your_langsmith_key
```

---

## ▶️ Usage

Run the application:

```bash
python main.py
```

Example input:
```text
Analyze the impact of generative AI on enterprise software development.
```

Example output:
- Key insights
- Identified risks
- Strategic opportunities

---

## 🔍 Observability

This project supports **LangSmith tracing** for:
- Prompt inspection
- Tool invocation tracking
- Agent decision visibility
- Debugging and optimization

---

## 🛠️ Technologies Used

- Python 3.10+
- LangChain (v0.2+)
- Google Gemini / compatible LLMs
- Pydantic
- LangSmith
- Virtual environments (.venv)

---

## 📌 Roadmap

- Convert agents to LangGraph nodes
- Add Pydantic output schemas
- Multi-agent collaboration
- RAG integration with vector databases
- API layer using FastAPI
- Unit and integration tests

---

## 🤝 Contributing

Contributions are welcome.  
Please follow clean commit practices and ensure compatibility with LangChain v0.2+.

---

## 📄 License

This project is licensed under the MIT License.
