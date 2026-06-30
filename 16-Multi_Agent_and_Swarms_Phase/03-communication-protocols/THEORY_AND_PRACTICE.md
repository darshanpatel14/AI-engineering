# Topic 03: Communication Protocols

## 1. High-Level Theory: The Topologies of Talk
In a Multi-Agent System (MAS), how do the agents actually talk to each other?
If you have 10 agents, and they all talk to each other simultaneously, you get $10 \times 9 = 90$ distinct communication channels. This is chaos. Token limits will be exhausted instantly, and the agents will suffer from "Groupthink" (echoing each other's hallucinations).

To fix this, Engineers enforce rigid **Communication Topologies** (Protocols).

### The 4 Standard Protocols
1. **The Chain (Sequential):** Agent A -> Agent B -> Agent C. Perfect for data pipelines (e.g., Researcher -> Coder -> QA).
2. **The Star (Supervisor):** A central Manager talks to A, B, and C independently. A, B, and C are physically prevented from talking directly to each other.
3. **The Broadcast (Pub/Sub):** The Orchestrator broadcasts a global message ("The server is down!") to all agents simultaneously.
4. **The Mesh (Fully Connected):** Only used for small debate groups (max 3 agents) where creative brainstorming is required.

### Why this matters
The choice of protocol determines the cost and success rate of your Swarm. If you are building an automated coding pipeline, you use the Chain. If you are building a Customer Support Swarm with specialized agents (Billing, Tech Support, Sales), you use a Star topology with a Router Agent in the center.

## 2. Industry Standard Frameworks
- **LangGraph:** Explicitly designed to map out these Communication Protocols using Graph Theory. Nodes are Agents, Edges are the communication channels.

## 3. The Worst-Case Scenarios 🚩

> [!CAUTION]
> **The Infinite Mesh Loop**
> In a Mesh topology, Agent A says "I think the answer is 4." Agent B says "No, I think it's 5." Agent A says "You might be right, but maybe 4." Agent B says "Let's compromise on 4.5." They debate forever until your API budget is drained.
> **Production Fix:** Every communication protocol MUST have a `max_turns` limit. If the conversation exceeds 5 turns without reaching a consensus token (`[FINAL_ANSWER]`), the Orchestrator must hard-terminate the conversation and escalate to a human.

## 4. Practice Lab
The `production_protocols.py` file demonstrates a Star Topology (Supervisor Pattern) routing a request to the correct worker, ensuring workers do not talk to each other.
