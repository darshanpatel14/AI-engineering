# Topic 04: The Primitive Model (OpenAI Swarm)

## 1. High-Level Theory: Lightweight Handoffs
In late 2024, OpenAI released an experimental, educational framework called `swarm`.
It was not meant for production, but it introduced a paradigm shift in how we think about Multi-Agent Systems. It completely rejected the heavy, complex abstractions of LangGraph and AutoGen in favor of the **Primitive Model**.

### The Two Primitives
OpenAI argued that a Multi-Agent system only requires two concepts:
1. **Agents:** An encapsulation of a System Prompt and a set of Tools.
2. **Handoffs:** An Agent can return *another Agent* as its output, seamlessly transferring control of the conversation.

### The Handoff Mechanism
If the user is talking to the `ReceptionistAgent`, and says "I want to buy a car", the `ReceptionistAgent` executes a Tool called `transfer_to_sales()`. 
This tool doesn't return a string. It returns the Python object `SalesAgent`.
The Orchestrator loop sees the returned Agent, updates its internal `current_agent` variable, and the next API call is automatically routed to the `SalesAgent` with the full chat history intact.

### Why this matters
It proves that you don't need complex Graph state machines or Pub/Sub message queues to build 80% of Swarm use-cases. The "Handoff" primitive is incredibly elegant for building interactive, multi-turn Chatbots that route users across different departments (e.g., Support -> Billing -> Retention).

## 2. Industry Standard Frameworks
- **OpenAI Swarm (Educational):** The reference implementation of the Primitive Model.
- **Pydantic AI / Vercel AI SDK:** Modern production frameworks are adopting this lightweight "return the next agent" pattern.

## 3. The Worst-Case Scenarios 🚩

> [!CAUTION]
> **The Handoff Ping-Pong**
> Agent A transfers to Agent B. Agent B looks at the context, gets confused, and transfers back to Agent A. They ping-pong forever until the API limit is hit.
> **Production Fix:** A primitive Swarm loop must track the `handoff_history`. If `A -> B -> A` is detected, or if the number of handoffs exceeds `MAX_HANDOFFS=3`, the Orchestrator must break the loop and force the current agent to reply directly to the user.

## 4. Practice Lab
The `production_primitive.py` file demonstrates a clean, dependency-free implementation of the Primitive Handoff model.
