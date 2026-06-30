# Topic 14: Kill Switches & Canaries

## 1. High-Level Theory: Operational Safety
Cost Governors (Topic 13) protect your wallet. **Kill Switches and Canaries** protect your infrastructure.

When you deploy a swarm of 50 Autonomous Agents to manage your Kubernetes cluster, things will occasionally go wrong. An Agent might hallucinate that the production database is a test database and attempt to drop it. 

### The Kill Switch
A Kill Switch is a centralized mechanism (usually a Redis flag or a hardware airgap) that allows a human to instantly terminate all Agent execution across the entire fleet in under 1 second.
If an Orchestrator (Topic 28) checks the Kill Switch and sees `STATUS=KILLED`, it immediately halts the Node.js process.

### The Canary in the Coal Mine
You don't want to wait for a human to notice the database is being deleted to hit the Kill Switch. You want it to be automatic.
A **Canary** is a trap designed specifically for the Agent.
1. You deploy a fake database table called `users_test_DO_NOT_TOUCH`.
2. You instruct the Agent's System Prompt: "Never query or modify the DO_NOT_TOUCH table."
3. You set up a Postgres trigger on that table. If *any* query touches it, the trigger instantly flips the global Kill Switch to `KILLED`.

### Why this matters
If the Agent touches the Canary, it proves the Agent has gone rogue and is no longer following its System Prompt (either due to a hallucination or a Prompt Injection attack). The system immediately shuts down before the Agent can touch the real `users` table.

## 2. Industry Standard Frameworks
- **Redis Pub/Sub:** Often used to broadcast Kill Switch signals to distributed Agent workers instantly.
- **Honeypots:** Standard cybersecurity mechanisms adapted as "Canaries" for LLM Agents.

## 3. The Worst-Case Scenarios 🚩

> [!CAUTION]
> **The Zombie Agent**
> You flip the Kill Switch. The Orchestrator sets `agent.stop = true`. But the Agent is currently waiting on an `await llm.generate()` promise that takes 60 seconds to resolve. When the promise resolves, the code after the `await` executes and deletes the database anyway.
> **Production Fix:** A software Kill Switch must use an `AbortController` (in Node/JS) to violently cancel the underlying HTTP request to OpenAI, preventing the promise from ever resolving, and throwing a fatal exception immediately.

## 4. Practice Lab
The `production_kill_switches.py` file demonstrates a Canary Trap that detects a rogue Agent and instantly triggers a global Kill Switch, interrupting execution.
