# Topic 05: Self-Refine & Critic Agents

## 1. High-Level Theory: The Dual-Agent Pattern
When a single LLM writes a piece of code, it is highly biased toward thinking its own code is perfect. If you ask the exact same LLM instance to "check for bugs", it will often say "Looks great!" even if it is completely broken.

The **Self-Refine / Critic Pattern** solves this by explicitly separating the creation process from the review process.
Instead of one Agent doing everything, you build two:
1. **The Actor (Generator):** Writes the initial code or essay.
2. **The Critic (Reviewer):** A completely separate Agent (often with a different system prompt, or even a different model like GPT-4o vs Claude) that is explicitly instructed to find flaws, security vulnerabilities, or logic errors in the Actor's output.

The Actor takes the Critic's feedback and refines the output. This loop continues until the Critic gives a passing score.

### Why this matters
This is the foundational pattern behind "Agentic Software Engineering". An AI programmer is useless without an AI code reviewer.

## 2. Industry Standard Frameworks
- **LangGraph:** Perfect for building cyclical graphs where `ActorNode -> CriticNode -> ActorNode` loops until a `score >= 8` condition is met.
- **CrewAI / AutoGen:** Multi-agent frameworks that natively support "Reviewer" roles.

## 3. The Worst-Case Scenarios 🚩

> [!CAUTION]
> **The infinite critique loop**
> If the Critic is too harsh, and the Actor is too dumb, the Actor will keep trying to fix the code, the Critic will keep rejecting it, and the loop will run forever, burning through tokens.
> **Production Fix:** Always implement a `max_refinement_steps` counter (e.g., maximum 3 loops). If the Actor cannot satisfy the Critic after 3 tries, surface the failure to the human user for manual intervention.

## 4. Practice Lab
The `production_self_refine.py` file demonstrates a standard Actor-Critic loop, showing how explicit adversarial feedback drastically improves the final output quality.
