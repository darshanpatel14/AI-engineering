# Topic 01: Long-Horizon Agents

## 1. High-Level Theory: Surviving the Marathon
Most LLM Agent tutorials show "Short-Horizon" tasks: *"Find the weather in NYC and email it to Bob."* This takes 3 loops and 15 seconds.

**Long-Horizon Agents** are designed for tasks that take days or weeks: *"Refactor our entire Express.js monolithic backend into 5 independent Next.js microservices."*

If you run a standard ReAct loop on a Long-Horizon task, it will crash. It will hit API rate limits, the context window will explode, or the server will reboot. 
To survive, Long-Horizon Agents rely on three pillars:
1. **Durable Execution:** State is saved to disk after every single thought. If the server dies, the Agent wakes up exactly where it left off.
2. **Sub-Goal Chunking:** The massive task is broken down into a Hierarchical Task Network (HTN, Phase 14) where no single task takes more than 5 minutes.
3. **Periodic Summarization:** The Agent actively compresses its own memories, converting raw conversation logs into abstract insights to save context space.

### JS Developer Context
In Node.js, you cannot use a `while(true)` loop or `setTimeout` for Long-Horizon agents. Node's event loop will eventually drop the memory or crash on an unhandled promise rejection. You must use tools like **Inngest** or **Temporal.io** which serialize Promises into a Postgres database.

## 2. Mathematical Concept: Markov Decision Processes (MDPs) over Time
In Reinforcement Learning, Agents operate in an MDP defined by $(S, A, P, R, \gamma)$.
- For short tasks, the discount factor $\gamma \approx 0.99$ works fine.
- For long horizons, the reward $R$ is so far in the future (e.g., tests finally passing on Day 3) that standard gradient descent fails (the "Sparse Reward" problem). 
- Long-Horizon Agents solve this by creating **Intrinsic Rewards**: giving themselves micro-points for completing sub-goals, keeping the math stable over thousands of steps.

## 3. The Worst-Case Scenarios 🚩

> [!CAUTION]
> **The Drift Effect**
> An Agent works on a codebase for 3 days. On Day 1, it decides to use `React.useContext`. By Day 3, its context window has shifted so much it forgets that decision and starts using Redux instead, creating a schizophrenic, broken architecture.
> **Production Fix:** Implement an **Architecture Decision Record (ADR)**. The Agent must maintain a dedicated, persistent JSON file where it documents every major architectural choice. It must inject this file into its System Prompt on every single boot.

## 4. Practice Lab
The `production_long_horizon.py` file demonstrates a simulated Durable Execution loop, showing how an Agent chunks work, persists state, and relies on an ADR to prevent "Drift" over long periods.
