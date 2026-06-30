# Topic 12: Anthropic Workflow Patterns

## 1. High-Level Theory: Standardizing Chaos
In early 2024, the term "Agent" meant a million different things. Anthropic published a foundational research paper titled "Building Effective Agents" which codified the chaos into **5 Standard Workflow Patterns**.

If you are building an AI product, you are almost certainly building one of these five patterns:

1. **Prompt Chaining:** (Pipeline). Output of LLM A goes directly into LLM B. No looping.
2. **Routing:** (Topic 21 from Phase 13). A cheap LLM categorizes the intent and routes the payload to one of several specialized workflows.
3. **Parallelization:** (Map-Reduce). Sending the same payload to 5 LLMs simultaneously to evaluate different criteria (e.g., one checks for spelling, one checks for security), then aggregating the results.
4. **Orchestrator-Worker:** (Manager-Subordinate). A central Manager LLM breaks down a task and delegates sub-tasks to smaller, specialized Worker LLMs.
5. **Evaluator-Optimizer:** (Actor-Critic / Reflexion). An LLM generates an output, a Critic LLM scores it, and it loops until a threshold is met.

### Why this matters
You no longer have to invent Agent architectures from scratch. You identify your business problem, pick one of the 5 Anthropic Patterns, and implement it using a framework like LangGraph.

## 2. Industry Standard Frameworks
- **Anthropic Documentation:** The canonical source for these patterns.
- **LangGraph / Vercel AI SDK:** Both have explicitly mapped their tutorials to match these 5 patterns.

## 3. The Worst-Case Scenarios 🚩

> [!CAUTION]
> **The Autonomous Fallacy**
> Developers often default to Pattern 5 (Evaluator-Optimizer) or raw Autonomous Loops (Topic 01) because they sound cool. But autonomous loops are incredibly unstable, slow, and expensive.
> **Production Fix:** Always start with Pattern 1 (Prompt Chaining). If your task can be solved by a straight line of 3 LLM calls, *do not use an Autonomous Agent*. Only use looping/evaluating patterns when the task is inherently unpredictable (like writing complex software).

## 4. Practice Lab
The `production_anthropic_patterns.py` file demonstrates a pseudo-code outline of all 5 Anthropic Workflow patterns, providing a structural blueprint for enterprise Agent architecture.
