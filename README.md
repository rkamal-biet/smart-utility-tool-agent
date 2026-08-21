# 🧰 Smart Utility Tool Agent

![Python](https://img.shields.io/badge/python-3.10+-blue.svg)
![LangGraph](https://img.shields.io/badge/LangGraph-StateGraph-1c3c3c)
![LangChain](https://img.shields.io/badge/LangChain-tools-1c3c3c)
![LangSmith](https://img.shields.io/badge/LangSmith-tracing-2f6feb)
![License](https://img.shields.io/badge/license-MIT-green.svg)

A **simple tool-calling agent** built with **LangGraph**, **LangChain tools**, an **OpenAI chat model** and **LangSmith tracing**.

The agent reads a question, decides on its own whether it needs a tool, calls it, and answers. Questions that need no tool ("hi", "what can you help with?") are answered directly — that routing decision is a real conditional edge in the graph, not a prompt-level suggestion.

This project started as a single Jupyter notebook (see [`notebooks/`](notebooks/)) and was then refactored into a clean, importable Python package — the structure most agent projects in industry converge on: one module per tool, a `graph.py` that owns the wiring, and a thin CLI on top.

## Contents

- [Architecture](#architecture)
- [Tools](#tools)
- [Project structure](#project-structure)
- [Setup](#setup)
- [Usage](#usage)
- [Example queries](#example-queries)
- [Watching the trace in LangSmith](#watching-the-trace-in-langsmith)
- [License](#license)

## Architecture

```mermaid
flowchart TD
    U[User question] --> A[agent node<br/>LLM + tools bound]
    A -->|tool_calls present| T[tools node<br/>ToolNode executes the call]
    T --> A
    A -->|no tool_calls| E[END - direct answer]
```

Every run starts at `agent`. If the LLM's response contains a tool call, `tools_condition` routes to the `tools` node, which executes it and hands control back to `agent` so the model can read the result and either call another tool or write the final answer. If the LLM didn't ask for a tool, the same conditional edge routes straight to `END` — that's the "Tool Required? No → Direct Answer" branch.

## Tools

| Tool | Module | What it does |
|---|---|---|
| `calculator` | `tools/calculator.py` | Arithmetic via a whitelisted AST evaluator — no `eval()`. Handles `+ − × ÷ **`, brackets, and `%` literals (`18%` → `0.18`). |
| `current_datetime` | `tools/datetime_tool.py` | Timezone-aware date/time via `zoneinfo`. Defaults to `Asia/Kolkata`. |
| `convert_units` | `tools/unit_converter.py` | Length, weight, volume and temperature conversions. |
| `word_counter` | `tools/word_counter.py` | Word, character and sentence counts for a piece of text. |
| `lookup_city_info` | `tools/city_lookup.py` | Structured lookup over a small predefined dataset of Indian cities — the "your own dataset" requirement. |

Every tool is a plain Python function decorated with `@tool`. The docstring is what the LLM reads to decide *when* to reach for it — that's why each one spells out exactly what kind of question it handles.

## Project structure

```
smart-utility-tool-agent/
├── smart_utility_agent/
│   ├── __init__.py          # exposes utility_agent and ask()
│   ├── config.py            # env vars + the ChatOpenAI model
│   ├── graph.py             # agent node, tool node, StateGraph wiring
│   ├── cli.py                # ask() helper + `python -m smart_utility_agent.cli "..."`
│   └── tools/
│       ├── __init__.py       # collects every tool into one `tools` list
│       ├── calculator.py
│       ├── datetime_tool.py
│       ├── unit_converter.py
│       ├── word_counter.py
│       └── city_lookup.py
├── notebooks/
│   └── smart_utility_tool_agent.ipynb   # the original single-notebook version
├── run_examples.py           # runs the assignment's example queries end to end
├── requirements.txt
├── .env.example
├── LICENSE
└── README.md
```

## Setup

**1. Clone and create a virtual environment**

```bash
git clone https://github.com/<your-username>/smart-utility-tool-agent.git
cd smart-utility-tool-agent
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\Activate.ps1
```

**2. Install dependencies**

```bash
pip install -r requirements.txt
```

**3. Add your keys**

```bash
cp .env.example .env             # Windows: Copy-Item .env.example .env
```

Then edit `.env`:

```ini
OPENAI_API_KEY=sk-proj-...
LANGSMITH_API_KEY=lsv2_pt_...
```

- OpenAI key → https://platform.openai.com/api-keys
- LangSmith key → https://smith.langchain.com → Settings → API Keys

## Usage

Run the bundled example queries (each one becomes a LangSmith trace):

```bash
python run_examples.py
```

Ask a one-off question from the command line:

```bash
python -m smart_utility_agent.cli "Convert 15 kilometers into miles."
```

Or use it from Python directly:

```python
from smart_utility_agent import ask

ask("Calculate 18% GST on ₹74,500.")
```

## Example queries

| Query | Tool called |
|---|---|
| Calculate 18% GST on ₹74,500. | `calculator("74500 * 0.18")` → 13,410.0 |
| Convert 15 kilometers into miles. | `convert_units(15, "kilometers", "miles")` → 9.3206 miles |
| What will ₹50,000 become after adding 12%? | `calculator("50000 + (50000 * 0.12)")` → 56,000.0 |
| How many words are in this paragraph? | `word_counter(text)` |
| Tell me today's date. | `current_datetime()` |
| Tell me about Bengaluru. | `lookup_city_info("Bengaluru")` |
| Hi! What can you help me with? | *no tool — answered directly* |

## Watching the trace in LangSmith

1. Run `python run_examples.py`.
2. Open https://smith.langchain.com and pick the project **`smart utility tool agent`**.
3. Open any run — it expands into exactly the architecture above:

```
User Request → LLM → Tool Selection → Tool Execution → Final Answer
```

For the "no tool needed" example, the trace is shorter: `User Request → LLM → Final Answer`, since the conditional edge sent it straight to `END`.

## License

MIT — see [LICENSE](LICENSE).
