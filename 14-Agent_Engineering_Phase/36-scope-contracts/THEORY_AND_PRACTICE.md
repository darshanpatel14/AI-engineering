# Topic 36: Scope Contracts

## 1. High-Level Theory: Stopping the "Helpful" Agent
You give an Agent a task: "Fix the padding on the Header component."
The Agent fixes the padding. Then it notices the Header uses an outdated version of React Router. So it upgrades React Router. That breaks 45 other files. It tries to fix those 45 files. 3 hours later, your entire app is rewritten and broken.

This is the **Scope Creep** failure mode. LLMs are trained to be "helpful", which often means they proactively try to fix things you didn't ask them to fix.

**Scope Contracts** are programmatic boundaries placed on the Agent before it is allowed to write a single line of code.

### The Implementation
1. **The Request:** "Fix Header padding."
2. **The Contract Generation:** The Agent is forced to output a JSON contract: `{"target_files": ["Header.tsx"], "forbidden_actions": ["updating package.json"]}`.
3. **The Enforcement:** The Workbench Orchestrator parses the JSON. If the Agent tries to execute a bash command like `npm install react-router`, the Workbench blocks it, citing the Contract.

### Why this matters
In large codebases, blast radius must be contained. Scope Contracts force the Agent to declare its intentions upfront, and allows the system to physically constrain the LLM's actions to only what was approved.

## 2. Industry Standard Frameworks
- **Pydantic / Zod:** Used to define the strict JSON schema for the Scope Contract.
- **Git hooks / File Watchers:** Used to physically enforce the contract (e.g., rejecting writes to files not listed in `target_files`).

## 3. The Worst-Case Scenarios 🚩

> [!CAUTION]
> **The Invisible Refactor**
> If you do not enforce file-level scope contracts, the Agent might "clean up" whitespace or rename variables in 10 files it happened to read while looking for a bug. This creates massive, unreadable Pull Requests.
> **Production Fix:** Implement a strict **File Write Whitelist**. The Agent must request permission to add a file to the whitelist. If it attempts to edit an un-whitelisted file, the Workbench throws a hard error.

## 4. Practice Lab
The `production_scope_contracts.py` file demonstrates how a Scope Contract is generated and used as a physical firewall to block an Agent from editing unauthorized files.
