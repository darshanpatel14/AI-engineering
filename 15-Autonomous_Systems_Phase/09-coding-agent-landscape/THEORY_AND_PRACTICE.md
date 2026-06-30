# Topic 09: The Coding Agent Landscape

## 1. High-Level Theory: IDEs vs CLI vs Sandboxes
As of late 2024 / early 2025, "Coding Agents" are the most valuable AI products on the market. However, they are not all built the same way. The landscape is divided into three distinct architectural patterns.

### 1. The IDE Native (Cursor / Windsurf)
These agents live directly inside your editor. 
**Pros:** They have perfect context of your unsaved files, your cursor position, and your terminal output.
**Cons:** They are bound to a GUI. You cannot easily run them in a CI/CD pipeline on a headless server.

### 2. The CLI Native (Claude Code / Aider)
These agents live in your terminal (`npm install -g @anthropic/claude-code`).
**Pros:** They are headless. You can script them. They can seamlessly interact with Git and Bash.
**Cons:** They cannot easily "see" visual UI changes (like testing a React component in a browser).

### 3. The Hosted Sandbox (Devin / OpenHands)
These agents run in the Cloud inside a Docker container (Topic 14-41).
**Pros:** Complete isolation. They can run complex, destructive commands without risking your local machine.
**Cons:** High latency, expensive, and difficult to sync back to your local development environment.

### Why this matters
You must pick the right architecture for the task. If you are fixing a CSS bug, use Cursor. If you want to automatically upgrade dependencies across 50 repos every Sunday, use Claude Code in a CI/CD pipeline.

## 2. Industry Standard Frameworks
- **Aider:** The undisputed king of open-source CLI coding agents.
- **Cursor:** The dominant IDE native agent.
- **OpenHands:** The leading open-source Sandbox agent.

## 3. The Worst-Case Scenarios 🚩

> [!CAUTION]
> **The Zombie CLI Agent**
> You run a CLI agent and tell it: "Keep running tests until they pass." It enters an infinite loop, secretly burning $50 of API credits over the weekend while you are asleep.
> **Production Fix:** CLI Agents MUST have hard iteration caps (e.g., `max_loops=5`) and strict budget caps. Never leave a terminal agent running unsupervised without a cost governor (Topic 13).

## 4. Practice Lab
The `production_landscape.py` file demonstrates how an Orchestrator selects the correct Agent Architecture (IDE, CLI, or Sandbox) based on the specific requirements of the user's task.
