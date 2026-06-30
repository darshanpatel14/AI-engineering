# Topic 32: Minimal Agent Workbench

## 1. High-Level Theory: The Sandbox
If standard chat models fail at coding (Topic 31), how do tools like Devin or SWE-Agent actually work?
They use an **Agent Workbench**.

A Workbench is a specialized orchestration loop (Topic 28) explicitly designed for writing software.
At its core, a Minimal Agent Workbench requires exactly 3 components:

1. **The Codebase State:** A local folder on disk containing the target repo.
2. **The Execution Environment:** A sandboxed bash shell (usually inside Docker) where the agent can run `npm run build` or `pytest`.
3. **The LSP (Language Server Protocol):** The agent needs real-time feedback. If it types `user.`, the LSP should tell it what methods exist on the `user` object, exactly like VSCode does for humans.

### The Loop
`Reason -> Edit File (Diff) -> Run Tests (Bash) -> Read Errors (LSP) -> Repeat`.

### Why this matters
By forcing the Agent to work inside a Workbench, you eliminate "Optimistic Hallucinations". The Agent cannot blindly guess that a function exists; the Workbench runs the code, throws an error, and forces the Agent to fix it before showing the result to the user.

## 2. Industry Standard Frameworks
- **SWE-Agent:** Open-source Python implementation of a coding workbench.
- **OpenHands:** Another leading open-source software engineering agent.

## 3. The Worst-Case Scenarios 🚩

> [!CAUTION]
> **The Dependency Spiral**
> An Agent is told to build a React component. It runs `npm start`. It fails because a package is missing. The Agent runs `npm install random-package`. That breaks peer dependencies. The Agent runs `npm audit fix --force`. Now the entire project is corrupted.
> **Production Fix:** A Workbench must have **Snapshot Reversions**. Before the Agent is allowed to run ANY destructive bash command (`npm install`, `rm`, `mv`), the Workbench must `git commit` the current state. If the Agent's actions break the build, the Workbench must automatically `git reset --hard` to bail out of the dependency spiral.

## 4. Practice Lab
The `production_minimal_workbench.py` file simulates the core event loop of an Agent Workbench, showing how code is edited, tested, and reverted if a Dependency Spiral is detected.
