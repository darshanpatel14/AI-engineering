# Topic 41: Workbench for Real Repos

## 1. High-Level Theory: The Final Architecture
We have learned 40 individual concepts about Agent Engineering.
Now, we must assemble them into the definitive Architecture required to let an AI safely edit a real-world, enterprise repository.

### The Complete Production Agent Pipeline
If you give an AI Agent a GitHub Repo URL, this is the exact sequence that must occur:

1. **Initialization (Topic 35):** Clone the repo, `npm install`, setup a safe Docker container.
2. **Repo Memory (Topic 34):** Generate an AST Index and Vector DB of the codebase so the Agent can search it.
3. **Scope Contract (Topic 36):** Agent declares `target_files`. Orchestrator locks down all other files.
4. **The Loop (Topic 01):** The Agent edits code, the Workbench catches syntax errors via LSP (Topic 37), forcing self-correction.
5. **Verification Gates (Topic 38):** The Workbench runs `npm run test`. If it fails, the Agent loops back.
6. **The Reviewer (Topic 39):** A separate Critic LLM analyzes the final code for logical flaws.
7. **Handoff (Topic 40):** The Agent packages the final approved code into a Pull Request and pauses, awaiting human approval to merge.

### Why this matters
An LLM is just a brain in a jar. It is useless on its own. The "Agent" is actually the orchestration pipeline wrapped *around* the LLM. 90% of your engineering time will be spent building the Sandbox, not prompting the model.

## 2. Industry Standard Frameworks
- **LangGraph / Phidata:** Used to wire this 7-step pipeline together.
- **Docker/Kubernetes:** Used to provide the secure Sandbox for Step 1.

## 3. The Worst-Case Scenarios 🚩

> [!CAUTION]
> **The Sandbox Escape**
> If you run a Coding Agent on your local Macbook instead of a Docker container, and it hallucinates a bash command to delete files or scrape your personal data, you have compromised your own machine.
> **Production Fix:** Real Repos must ONLY be edited inside Ephemeral Sandboxes (like E-2B or Docker). When the Agent finishes, extract the `git diff`, apply it to the real repo via GitHub API, and destroy the Sandbox container.

## 4. Practice Lab
The `production_real_repos.py` file demonstrates the skeleton of the complete 7-step pipeline, showing how an orchestrator transitions the Agent through all phases of professional software engineering.
