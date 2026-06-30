# Topic 11: Hierarchical Task Networks (HTN) & Evolutionary Planning

## 1. High-Level Theory: Breaking Down the Impossible
If you ask an LLM to "Build a full-stack Next.js app", it will fail. The task is too big. 
Standard ReWoo (Topic 02) might break it into 3 steps, but those steps are still too big.

**Hierarchical Task Networks (HTN)** is a planning algorithm borrowed from classic AI and video games (used heavily in games like Horizon Zero Dawn). 
Instead of a flat list of tasks, the Agent breaks a High-Level Goal into a Tree of Sub-Goals, and continues breaking those down until it reaches atomic, executable commands.

- **Level 1:** Build App
  - **Level 2A:** Setup Frontend
    - **Level 3A:** Run `npx create-next-app`
    - **Level 3B:** Write `index.tsx`
  - **Level 2B:** Setup Backend
    - **Level 3C:** Write `server.js`

### Evolutionary Planning
In a static HTN, the tree is generated upfront. But the real world is dynamic. If `npx create-next-app` fails because Node is missing, the Agent must dynamically *evolve* the tree, inserting a new sub-goal (`Install Node.js`) right in the middle of execution, without losing its place in the overall hierarchy.

## 2. Industry Standard Frameworks
- **AutoGPT / BabyAGI:** The earliest pioneers of dynamic task hierarchies.
- **LangGraph State:** Easily maintains hierarchical task queues in its global state.

## 3. The Worst-Case Scenarios 🚩

> [!CAUTION]
> **The Task Explosion**
> If an LLM is poorly prompted during the breakdown phase, it might generate 50,000 microscopic sub-tasks (e.g., "Press the 'A' key, Press the 'P' key..."). The Agent will become paralyzed by its own queue.
> **Production Fix:** You must enforce a "Granularity Floor". The System Prompt for the Planner must state: "Do not break tasks down further than single terminal commands or single API calls."

## 4. Practice Lab
The `production_htn.py` file demonstrates how an Agent manages a dynamic Hierarchical Task Network, breaking down goals and evolving the plan when it encounters failures.
