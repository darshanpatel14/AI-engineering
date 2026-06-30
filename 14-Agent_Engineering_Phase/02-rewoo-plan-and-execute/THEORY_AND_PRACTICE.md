# Topic 02: ReWoo (Reasoning Without Observation) & Plan-and-Execute

## 1. High-Level Theory: The Problem with the Loop
The standard Agent Loop (Topic 01) is strictly sequential:
`Think -> Call Tool 1 -> Wait -> Think -> Call Tool 2 -> Wait`

If an agent is asked to "Research Apple, Microsoft, and Google", it will research Apple, wait for the network request to finish, then research Microsoft, wait, etc. This is incredibly slow and wastes tokens because the LLM is constantly re-evaluating the entire history at every step.

**ReWoo (Reasoning Without Observation)** and the **Plan-and-Execute** pattern fix this by separating the "Brain" from the "Hands".

### How it works:
1. **The Planner:** You give the user's prompt to an LLM. It outputs a complete *Dependency Graph* or a *Plan* upfront. (e.g., `[Task 1: Search Apple, Task 2: Search MSFT, Task 3: Search GOOG, Task 4: Summarize Tasks 1-3]`).
2. **The Executor:** The Planner LLM shuts down. A dumb execution script (Python/JS) takes the plan, realizes Tasks 1, 2, and 3 are independent, and executes all three *in parallel* instantly.
3. **The Synthesizer:** Finally, another LLM call is made to summarize the results (Task 4).

### Why this matters
ReWoo drops token costs by 60% and execution time by 80% because it skips the repetitive "Think-Wait-Think" loop in favor of upfront planning and parallel execution.

## 2. Industry Standard Frameworks
- **LangGraph:** `Plan-and-Execute` is a primary architectural template in LangGraph.

## 3. The Worst-Case Scenarios 🚩

> [!CAUTION]
> **The Rigid Plan Failure**
> If the Planner creates a 5-step plan, and Step 2 fails (e.g., the website is down), a naive Plan-and-Execute agent will just blindly proceed to Step 3, resulting in a completely broken final output.
> **Production Fix:** The Executor must have "Error Feedback Routing". If a step fails, the Executor must pause and pass the error back to the Planner LLM so it can generate a *Revised Plan*.

## 4. Practice Lab
The `production_rewoo.py` file demonstrates how separating the Planning phase from the Execution phase allows for massive parallelization and cost savings.
