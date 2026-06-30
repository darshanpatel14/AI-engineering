# Topic 16: Checkpoints & Rollbacks

## 1. High-Level Theory: The Undo Button for AI
If a human types the wrong code in an IDE, they press `Cmd + Z`.
If an Agent deletes a critical API route, realizes it made a mistake 5 loops later, and tries to rewrite the API route from memory, it will likely hallucinate and fail.

**Checkpoints & Rollbacks** provide a programmatic "Undo Button" for Autonomous Systems.
Because Agents operate in loops, they generate "State" over time. A robust Orchestrator takes a snapshot of the environment (the codebase, the DB, the Agent's memory) at the beginning of *every single loop*.

### The MCTS (Monte Carlo Tree Search) Connection
Checkpoints aren't just for fixing accidents. They are required for advanced AI reasoning (like OpenAI's o1).
If an Agent is trying to solve a hard math problem, it will create a Checkpoint. It will try Path A. Path A fails. The Agent calls the `rollback()` tool, instantly restoring the environment to the Checkpoint, and tries Path B.

### Why this matters
Without Checkpoints, an Agent is forced to plow forward through its own mistakes. With Checkpoints, an Agent can systematically explore a "Tree" of possible solutions, reverting states that lead to dead ends.

## 2. Industry Standard Frameworks
- **Git:** The ultimate codebase checkpointing tool. An Agent Workbench should run `git commit -m "Auto-save"` before every single Agent action.
- **Docker Commit:** Used to snapshot the entire file system of the Sandbox.

## 3. The Worst-Case Scenarios 🚩

> [!CAUTION]
> **The State Desync**
> The Orchestrator rolls back the Codebase using `git reset --hard`. But it forgets to rollback the Postgres Database Sandbox. The Agent resumes execution, reads the Codebase (which says the user table doesn't exist yet), but reads the DB (which says the user table already exists). The Agent crashes due to the hallucinated desync.
> **Production Fix:** A Rollback must be **Atomic**. When an Agent calls `rollback()`, the Orchestrator must revert the Code, the Database, and the Agent's internal Context Memory simultaneously. If one fails, the entire Sandbox must be destroyed and rebuilt.

## 4. Practice Lab
The `production_checkpoints.py` file simulates an Atomic Rollback, demonstrating how an Agent can explore a bad path, realize its mistake, and revert both code and memory to try again.
