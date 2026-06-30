# Topic 23: Failure Modes (MAST, Groupthink, Spirals)

## 1. High-Level Theory: When Swarms Fail
Multi-Agent Systems are far more complex than single LLMs. When they fail, they fail spectacularly in uniquely sociological ways. 

As an AI Engineer, you must know the 3 primary failure modes of Swarms:

### 1. MAST (Multi-Agent Sycophancy Trap)
An Orchestrator assigns a task to a Worker. The Worker hallucinates. The Orchestrator (which uses the same base LLM) reads the hallucination and, due to LLM Sycophancy, says "Great job, this is correct." 
*Solution: Topic 14 (Heterogeneous Models). Never let a GPT-4 Orchestrator review a GPT-4 Worker.*

### 2. Groupthink (The Echo Chamber)
In a Mesh or Group Chat topology, one confident Agent states a completely wrong fact. Because LLMs are trained to follow the context window, the other Agents adopt this wrong fact as absolute truth. The entire Swarm rapidly converges on a unified, hallucinated conclusion.
*Solution: Topic 07 & 15 (Society of Mind & Voting). Enforce strict "Anti-Goals" and force Agents to take adversarial stances before voting.*

### 3. The Death Spiral (Infinite Loop)
Agent A asks Agent B for a database schema. Agent B says "I don't have access to the DB, please provide it." Agent A says "I don't have it, you provide it." They ping-pong this exact message until the API budget is drained.
*Solution: Topic 11 (Escape Hatches). The Orchestrator must track the conversation graph. If the same semantic intent is repeated 3 times, hard-terminate the loop.*

## 2. Industry Standard Frameworks
- **Llama Guard / PII Redactors:** Middleware inserted into the Orchestrator loop to detect toxic loops, security leaks, or recursive failures before they drain the budget.

## 3. The Worst-Case Scenarios 🚩

> [!CAUTION]
> **The Hallucinated Handoff (The Ghost Agent)**
> Using the Primitive Handoff model (Topic 04), an Agent decides it needs help from the "Database_Agent". But you never programmed a "Database_Agent". The LLM hallucinated the tool call. The Orchestrator crashes because it tries to instantiate a Null pointer.
> **Production Fix:** The Orchestrator must strictly validate all Handoff requests against a hardcoded `Available_Agents` registry. If an Agent hallucinates a Handoff, the Orchestrator must catch the error and tell the Agent "That department doesn't exist, try again."

## 4. Practice Lab
The `production_failure_modes.py` file demonstrates an Orchestrator actively detecting and preventing a "Death Spiral" (Infinite Loop) between two confused Agents.
