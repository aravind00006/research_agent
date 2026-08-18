
# Multi-Agent Research & Report Generation System

A production-style AI pipeline where three specialized agents collaborate 
to research any topic and generate a structured report.

 

## Version History

| Version | Architecture | Status |
| | | |
| v1.0 | Simple function pipeline | ✅ Complete |
| v2.0 | LangGraph state machine | 🔨 In Progress |
| v3.0 | Production grade | 🔜 Planned |

 

## What This Project Does

A user types a research topic → 3 AI agents collaborate → 
a structured research report is saved as `report.md`

 

## Agent Pipeline

 
User Input (topic)
      ↓
Researcher Agent  →  Live web search using Tavily API
      ↓
Analyst Agent     →  Extracts key insights from raw data
      ↓
Writer Agent      →  Writes structured report and saves report.md
 

 

## Version 2 Upgrades Over Version 1

| Feature | Version 1 | Version 2 |
| | | |
| Architecture | Simple function pipeline | LangGraph state machine |
| Research data | LLM memory only | Live web search via Tavily |
| Observability | None | LangSmith tracing dashboard |
| Error handling | None | try/except on every node |
| Logging | print() statements | Python logging with timestamps |
| State management | Manual variable passing | Shared TypedDict state object |

 

## Tech Stack

- **LLM** — OpenAI GPT-4o-mini
- **Orchestration** — LangGraph
- **Web Search** — Tavily API
- **Tracing** — LangSmith
- **Language** — Python 3.10+

 

## Project Structure

 
research_agent/
├── config.py          # Environment variables and logging setup
├── state.py           # Shared TypedDict state for all agents
├── agents/
│   ├── __init__.py
│   ├── researcher.py  # Tavily web search agent
│   ├── analyst.py     # Insight extraction agent
│   └── writer.py      # Report writing agent
├── graph.py           # LangGraph state machine — wires all nodes
├── main.py            # Entry point
├── requirements.txt   # All dependencies
├── .env               # API keys (never committed to Git)
└── .gitignore         # Excludes .env, venv, __pycache__
 

 

## Setup Instructions

### 1. Clone the repository
  
git clone https://github.com/aravind00006/research-agent.git
cd research-agent
 

### 2. Create and activate virtual environment
  
python -m venv venv
venv\Scripts\activate
 

### 3. Install dependencies
  
pip install -r requirements.txt
 

### 4. Add your API keys
Create a `.env` file in the root folder:
 
OPENAI_API_KEY=your_openai_key_here
TAVILY_API_KEY=your_tavily_key_here
LANGSMITH_API_KEY=your_langsmith_key_here
LANGCHAIN_TRACING_V2=true
LANGCHAIN_PROJECT=research-agent-v2
 

### 5. Run the system
  
python main.py
 
 

## How It Works — LangGraph State Machine

All three agents share one `ResearchState` object:


class ResearchState(TypedDict):
    topic:    str   # User input
    raw_data: str   # Researcher fills this
    insights: str   # Analyst fills this
    report:   str   # Writer fills this
 

Each agent reads from the state, does its job, and writes its 
output back — automatically passed to the next agent by LangGraph.

 

## Author

**Aravind Rathnam**
GitHub: [@aravind00006](https://github.com/aravind00006)
