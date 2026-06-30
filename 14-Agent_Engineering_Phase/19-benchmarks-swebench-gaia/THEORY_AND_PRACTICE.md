# Topic 19: Benchmarks (SWE-bench & GAIA)

## 1. High-Level Theory: Proving Agents Work
In 2022, everyone evaluated LLMs by asking them to write poems or solve riddles (MMLU benchmark). 
But autonomous agents are designed to *take action* over long periods of time. A poem doesn't prove an agent can fix a bug in a 100,000-line codebase.

To prove an Agent framework (like LangGraph or AutoGen) is actually good, the industry uses **Agentic Benchmarks**.

### SWE-bench (Software Engineering Benchmark)
Created by Princeton, SWE-bench is the gold standard for Coding Agents (like Devin or SWE-Agent).
It consists of 2,294 real-world GitHub issues from popular Python repositories (like Django and Scikit-learn).
The Agent is given the codebase, the issue description, and a bash terminal. It must read the code, find the bug, write the fix, and run the tests. If the tests pass, the Agent scores a point.
*(As of mid-2024, the best AI agents still only solve about 15-20% of SWE-bench!)*

### GAIA (General AI Assistant Benchmark)
Created by Meta and Yann LeCun, GAIA tests General Purpose Agents.
It asks questions that require web browsing, opening PDFs, running python scripts, and doing math. 
Example: *"Download the Q3 earnings report for Apple, find the revenue on page 14, divide it by the number of days in the quarter, and tell me the daily revenue."*

## 2. Industry Standard Frameworks
- **SWE-bench:** Used to evaluate Devin, SWE-Agent, and OpenHands.
- **GAIA:** Used to evaluate multi-modal agents that handle web and file tasks.

## 3. The Worst-Case Scenarios 🚩

> [!CAUTION]
> **Goodhart's Law (Overfitting)**
> "When a measure becomes a target, it ceases to be a good measure." 
> If you prompt your Agent specifically to pass SWE-bench by hardcoding Django test-runners into its system prompt, your Agent will score 30% on SWE-bench but instantly fail when a user asks it to fix a Next.js app in the real world.
> **Production Fix:** Never hardcode benchmark-specific logic into your Agent's system prompt. Evaluate on hold-out sets (SWE-bench Lite).

## 4. Practice Lab
The `production_swebench.py` file simulates the SWE-bench evaluation loop, demonstrating how Agents are graded based on their ability to execute terminal commands and pass unit tests, rather than their conversational eloquence.
