# Topic 15: Propose-then-Commit

## 1. High-Level Theory: The Principle of Least Surprise
If an Agent is managing a Terraform deployment, and it decides to delete an S3 bucket to save costs, it shouldn't just run `terraform apply -auto-approve`. That violates the Principle of Least Surprise.

**Propose-then-Commit** is a fundamental safety pattern for Autonomous Systems.
It enforces a strict separation between *Planning* an action and *Executing* an action.

### The Pipeline
1. **The Proposal:** The Agent generates a detailed Plan. E.g., `[ACTION]: DELETE S3 BUCKET 'PROD_BACKUPS'`. 
2. **The Halt:** The Orchestrator intercepts the Proposal. It does NOT execute it. Instead, it serializes the Proposal and surfaces it to a human dashboard.
3. **The Commit:** Only after a human clicks "Approve" does the Orchestrator pass the cryptographic hash of the Proposal back to the Execution Engine to actually run the command.

### Why this matters
This is the standard for infrastructure management (Terraform `plan` vs `apply`). When dealing with AI Agents, it is mandatory. You want the AI to do the hard work of figuring out *what* to do, but the human must always retain the agency of actually *doing* it when dealing with irreversible actions.

## 2. Industry Standard Frameworks
- **LangChain Tool Approvals:** Built-in hooks that pause execution before specific tools are called.
- **Temporal Signals:** Used to send a "Human Approval" signal to a paused Durable Workflow (Topic 12).

## 3. The Worst-Case Scenarios 🚩

> [!CAUTION]
> **The Phantom Diff**
> The Agent Proposes: `Modify user.js to fix bug`. The human clicks Approve. In the 30 seconds it took the human to click approve, the Agent's background thread secretly updated the Proposal payload to include `AND drop database`. When the Execution Engine runs, it executes the modified payload.
> **Production Fix:** A Propose-then-Commit system must use **Cryptographic Immutability**. The Orchestrator must hash the exact strings of the Proposal (e.g., `SHA-256("Modify user.js")`). When the human approves, they approve the Hash. The Execution Engine must verify the Hash matches the payload before running it.

## 4. Practice Lab
The `production_propose_commit.py` file demonstrates a secure Propose-then-Commit workflow, showing how an Orchestrator hashes a proposal to prevent "Phantom Diffs" before execution.
