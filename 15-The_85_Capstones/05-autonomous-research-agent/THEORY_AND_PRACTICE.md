# Capstone 05: Autonomous Research Agent

## 1. High-Level Theory: ReAct vs. Plan-and-Execute
In Project 01, we built a **ReAct** agent (Reason -> Act -> Observe). ReAct is great for short tasks ("Write a script and run it"). 

However, ReAct fails catastrophically at deep research. If you ask a ReAct agent to "Research the impact of quantum computing on modern cryptography", it will search Google, read one paragraph, get distracted, search something else, and eventually output a shallow, garbage answer. It lacks long-term memory and foresight.

### The Solution: Plan-and-Execute Architecture
Production research agents separate the "Planning" from the "Executing".
1. **The Planner:** An LLM receives the prompt and writes a strict, 5-step roadmap. (e.g., Step 1: Search Wikipedia for Quantum Cryptography. Step 2: Read latest Arxiv papers. Step 3: Summarize.)
2. **The Executor:** A smaller, faster agent takes *only* Step 1 and executes it perfectly. Then it returns the data to the Planner.
3. **The Synthesizer:** Once all 5 steps are done, a final LLM reads the compiled research and writes the final report.

## 2. Industry Frameworks: LangGraph / Search APIs
To give an AI access to the live internet, we use tools like `DuckDuckGoSearchRun` or `TavilySearchResults`. We bind these tools to the Executor agent.

## 3. The Worst-Case Scenarios 🚩

> [!CAUTION]
> **The Hallucination Echo Chamber**
> If the Agent searches the web and finds an SEO-spam website containing fake news, it will ingest that data as "fact" and include it in its final report. Even worse, if it searches again to verify, it might find *another* fake news site citing the first one.
> **Production Fix:** You MUST strictly whitelist the domains the Agent is allowed to search (e.g., `site:arxiv.org` or `site:nature.com`), or use a secondary "Fact Checker" agent to verify the sources against a known baseline.

> [!WARNING]
> **The infinite Rabbit Hole**
> Web scrapers often get stuck clicking "Next Page" on Wikipedia forever, burning API credits.
> **Production Fix:** The Executor must have a hard-coded `max_search_depth=3` limit.

## 4. Practice Lab
The `production_research_agent.py` file demonstrates a lightweight version of the Plan-and-Execute loop, giving a local LLM the power to search DuckDuckGo to answer questions about events that happened *after* its training cutoff date!
