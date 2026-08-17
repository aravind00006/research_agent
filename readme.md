# Multi-Agent Research & Report Generation System

> A production-style agentic AI pipeline that takes any research topic and generates a structured, professional report using three specialized AI agents working in sequence.


## What This Project Does

You type a topic. Three AI agents collaborate to produce a full research report:

```
User Input → [Researcher Agent] → [Analyst Agent] → [Writer Agent] → Final Report (.md)
```

Each agent has a specialized role, a defined system prompt, and passes its output as context to the next agent — this is the core pattern of **multi-agent orchestration**.

---

## Architecture

```
research_agent/
│
├── main.py                  ← Entry point — runs the full pipeline
├── config.py                ← OpenAI client setup, model config
├── agents/
│   ├── __init__.py
│   ├── researcher.py        ← Agent 1: Searches and collects raw information
│   ├── analyst.py           ← Agent 2: Extracts key insights from raw data
│   └── writer.py            ← Agent 3: Writes the final structured report
├── requirements.txt
├── .env                     ← Your API key (never commit this)
└── .gitignore
```

---

## The Three Agents

| Agent | Role | Temperature | Output |
|---|---|---|---|
| **Researcher** | Collects comprehensive facts on the topic | `0.3` (factual) | Raw research data |
| **Analyst** | Extracts key findings, stats, and trends | `0.2` (precise) | Structured insights |
| **Writer** | Writes a professional, readable report | `0.6` (natural) | Final `.md` report |

---

## Tech Stack

- **Language:** Python 3.10+
- **LLM:** OpenAI GPT-4o-mini
- **Libraries:** `openai`, `python-dotenv`
- **Output format:** Markdown report saved locally

---

## Quickstart

### 1. Clone the repo

```bash
git clone https://github.com/YOUR_USERNAME/research-agent.git
cd research-agent
```

### 2. Create and activate a virtual environment

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Mac/Linux
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Set up your API key

Create a `.env` file in the root directory:

```
OPENAI_API_KEY=your_openai_api_key_here
```

> Never commit your `.env` file. It is already listed in `.gitignore`.

### 5. Run the pipeline

```bash
python main.py
```

You will be prompted to enter a topic:

```
Enter research topic: artificial intelligence in healthcare
```

The pipeline will print its progress at each step and save the final report to `report.md`.

---

## Sample Output

```
==================================================
Starting Multi-Agent Research Pipeline
Topic: artificial intelligence in healthcare
==================================================

[Researcher] Researching: artificial intelligence in healthcare
[Researcher] Done. (2847 chars collected)

[Analyst] Analysing data...
[Analyst] Done. Insights extracted.

[Writer] Writing final report...
[Writer] Done. Report ready.

==================================================
Pipeline Complete!
==================================================

Report saved to report.md
```

The generated `report.md` follows this structure:

```
# Artificial Intelligence in Healthcare

## Executive Summary
## Key Findings
## Detailed Analysis
## Conclusion
```

---

## Key Concepts Demonstrated

- **Multi-agent orchestration** — Specialized agents with distinct roles working in sequence
- **Prompt engineering** — Each agent has a carefully designed system prompt and temperature setting
- **State passing** — Output of each agent becomes the input context for the next
- **Separation of concerns** — Each agent lives in its own file with a single responsibility
- **Production folder structure** — Organized for readability, scalability, and GitHub presentation

---

## Roadmap

This is **Version 1 (Demo)**. Future versions will add:

- **Version 2** — LangGraph state management, web search tool (Tavily), streaming output, better error handling
- **Version 3** — FastAPI backend, LangSmith tracing, RAGAS evaluation, Streamlit dashboard, Docker deployment

---

## Why I Built This

Multi-agent systems are the fastest-growing area in enterprise AI in 2026. This project demonstrates the foundational pattern — specialized agents collaborating through structured pipelines — that underpins production systems at companies like Deloitte, Cognizant, and Optum.

Building this from scratch (rather than using a framework abstraction) ensures I understand every layer of the architecture — which is what matters in engineering interviews.

---

## License

MIT — free to use, fork, and build on.

---

## Author

**Aravind Rathnam** — AI Engineer specializing in Generative AI, Agentic Systems, and RAG Pipelines
