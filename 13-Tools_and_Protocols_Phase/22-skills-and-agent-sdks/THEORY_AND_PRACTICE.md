# Topic 22: Skills and Agent SDKs

## 1. High-Level Theory: Reusable Agent Brains
In Phase 13, we've talked about Tools, Prompts, and MCP Servers.
But configuring an AI Agent involves wiring all these things together manually for every project. 

The industry is moving toward **Skills**. 
A Skill is a pre-packaged bundle containing:
- Specific Prompts ("You are a Data Scientist.")
- Specific Tools (Python execution environment, Pandas).
- Specific configurations (Temperature, Router logic).

When you use a modern **Agent SDK** (like Vercel AI SDK, LangGraph, or AutoGen), you don't build Agents from scratch. You instantiate an empty LLM and "equip" it with Skills.

### Why this matters
Skills are composable. You can build a "Jira Skill" once, and equip it to your Code Review Agent, your QA Agent, and your Product Manager Agent. 

## 2. Industry Standard Frameworks
- **Microsoft AutoGen:** Highly focused on equipping agents with specific Python/Docker execution skills.
- **Vercel AI SDK Core:** The `tool()` function allows for seamless composability of skills in JavaScript/TypeScript.

## 3. The Worst-Case Scenarios 🚩

> [!CAUTION]
> **The Skill Conflict**
> If you equip an Agent with a "Copywriter Skill" (which instructs it to be verbose and creative) and a "Terminal Skill" (which instructs it to output raw bash scripts without formatting), the LLM will suffer from a personality split. It will output bash scripts wrapped in flowery creative writing, crashing your execution pipeline.
> **Production Fix:** Skills must be strictly scoped. Never combine creative/generative skills with strict/deterministic execution skills in the same Agent. Use the Routing Layer (Topic 21) to separate them.

## 4. Practice Lab
The `production_skills.py` file simulates the concept of an Agent SDK where an empty LLM is dynamically "equipped" with modular skill bundles.
