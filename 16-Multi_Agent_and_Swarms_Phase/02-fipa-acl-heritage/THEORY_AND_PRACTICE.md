# Topic 02: FIPA ACL Heritage

## 1. High-Level Theory: Learning from the 1990s
AI Agents are not new. Academic computer scientists have been building "Multi-Agent Systems" since the 1990s using rule-based logic (before Deep Learning).

Back then, researchers realized that if Agent A wants to talk to Agent B, they need a standardized language. They created the **FIPA ACL (Foundation for Intelligent Physical Agents - Agent Communication Language)**.

While modern LLM frameworks (like AutoGen or CrewAI) don't use FIPA explicitly, they have secretly inherited its exact architecture.

### The FIPA Message Structure
In FIPA, every message passed between Agents is a structured Envelope containing:
- `sender`: Which Agent sent this? (e.g., `QA_Agent`)
- `receiver`: Who is this for? (e.g., `Coder_Agent`)
- `performative`: What is the *intent* of this message? (e.g., `REQUEST`, `INFORM`, `PROPOSE`, `REJECT`)
- `content`: The actual payload (e.g., `"Line 42 has a bug."`)

### Why this matters
Beginners build LLM Swarms by just passing raw strings of conversational text between Agents (`Agent A: "Hey can you fix this?"`). This is slow and prone to failure.
Professional Swarms pass structured JSON Envelopes (inspired by FIPA ACL). If the Orchestrator sees the `performative` is `REJECT`, it can mathematically route the message back to the Coder without even invoking an LLM to read the `content`.

## 2. Industry Standard Frameworks
- **Microsoft AutoGen:** Heavily relies on structured message passing between Actor-model agents, echoing FIPA principles.

## 3. The Worst-Case Scenarios 🚩

> [!CAUTION]
> **The Hallucinated Recipient**
> You have a group chat of 5 agents. Agent A sends a text: `"Can someone run the tests?"` Because there is no strict `receiver` field, Agent B (the Designer) gets confused, hallucinates that it is a QA tester, and tries to run tests, crashing the system.
> **Production Fix:** All inter-agent communication MUST be strictly addressed. An agent must output a structured JSON message explicitly declaring the exact `receiver` (e.g., `QA_Agent`). The Orchestrator must enforce this routing.

## 4. Practice Lab
The `production_fipa_acl.py` file demonstrates how modern LLM Swarms pass structured Envelopes (borrowing from FIPA ACL) rather than raw text, allowing an Orchestrator to route messages deterministically.
