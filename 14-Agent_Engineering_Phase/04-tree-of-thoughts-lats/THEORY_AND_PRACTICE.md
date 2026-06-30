# Topic 04: Tree of Thoughts (ToT) & LATS

## 1. High-Level Theory: Exploring Multiple Paths
In standard Prompting (or even ReAct), the LLM generates a single path of reasoning. If that path is wrong, the entire execution fails.

**Tree of Thoughts (ToT)** changes the architecture. 
Instead of asking the LLM for *the* answer, you ask the LLM for *3 possible approaches* to the problem. You then evaluate each approach, pick the best one, and ask the LLM to expand on it. It creates a branching tree of reasoning.

**LATS (Language Agent Tree Search)** combines ToT with Reflexion (Topic 03).
It creates a Tree of Thoughts, tests the paths using actual external tools, uses an LLM Critic to score the results (e.g., "Path A scored 8/10, Path B scored 2/10"), and drops the bad paths. It behaves exactly like a chess engine (Monte Carlo Tree Search), but using words instead of math.

### Why this matters
LATS is the most powerful reasoning architecture currently known for Autonomous Agents. It is highly compute-intensive, but it solves complex coding, math, and logic problems that standard ReAct loops fail at completely.

## 2. Industry Standard Frameworks
- **LangGraph:** Heavily used to implement LATS (Language Agent Tree Search) state machines.
- **OpenAI o1:** Uses a proprietary version of MCTS (Monte Carlo Tree Search) internally during its "Thinking" phase.

## 3. The Worst-Case Scenarios 🚩

> [!CAUTION]
> **The API Cost Explosion**
> If you ask an LLM to generate 3 branches, and then 3 sub-branches for each of those, and then evaluate all 9 paths using another LLM... you just made 13 API calls to GPT-4 for a single user query. If this is hooked up to a public chatbot, you will go bankrupt in a day.
> **Production Fix:** Never use ToT/LATS for real-time user-facing features (like chatbots). Use them exclusively for asynchronous background tasks (e.g., "Review this massive Pull Request overnight").

## 4. Practice Lab
The `production_tot_lats.py` file simulates a Tree of Thoughts (ToT) evaluation, demonstrating how generating multiple branches and explicitly scoring them prevents the Agent from getting stuck down a dead-end reasoning path.
