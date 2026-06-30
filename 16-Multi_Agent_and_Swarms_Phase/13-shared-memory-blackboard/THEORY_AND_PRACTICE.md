# Topic 13: Shared Memory (The Blackboard Pattern)

## 1. High-Level Theory: The Global Whiteboard
When multiple Agents are collaborating on a single problem, they often need access to the same facts. 
If Agent A figures out the user's IP Address, Agent B (the Security Agent) shouldn't have to re-ask the user for their IP.

Instead of Agent A sending a direct message to Agent B (which scales poorly), we use the **Blackboard Pattern**.

### The Blackboard Architecture
The Blackboard is a central data structure (a JSON object, a Redis cache, or a Postgres table).
- Any Agent can **Write** to the Blackboard: `Blackboard.set("target_ip", "192.168.1.1")`
- Any Agent can **Read** from the Blackboard: `ip = Blackboard.get("target_ip")`

The Orchestrator injects the *current state* of the Blackboard into the System Prompt of every active Agent on every API call. 

### Why this matters
The Blackboard acts as the "Global State" for your Multi-Agent System. It perfectly decouples the Agents from each other. Agent A doesn't even need to know Agent B exists; it just writes its findings to the Blackboard, and Agent B reads them. This makes adding or removing Agents from the Swarm frictionless.

## 2. Industry Standard Frameworks
- **LangGraph:** The `StateGraph` object is essentially a Blackboard. Every node (Agent) reads the state, mutates it, and returns it.

## 3. The Worst-Case Scenarios 🚩

> [!CAUTION]
> **The Race Condition (State Corruption)**
> Agent A (Parallel Worker) and Agent B (Parallel Worker) both try to update the `active_users` array on the Blackboard at the exact same millisecond. Agent B overwrites Agent A's data. The system state is now corrupted.
> **Production Fix:** If your Swarm runs asynchronously (Topic 09), your Blackboard MUST use standard Database Concurrency Controls. You must use Mutex Locks in Python, or optimistic concurrency in Postgres, to ensure Agents cannot trample over each other's state updates.

## 4. Practice Lab
The `production_blackboard.py` file demonstrates a shared state dictionary that multiple Agents read from and write to independently, solving a puzzle collaboratively.
