# Topic 39: The Reviewer Agent (Automated PRs)

## 1. High-Level Theory: The Final Boss of Coding
The Coding Agent (Topic 32) wrote the code. It passed the LSP tests (Topic 37) and the Verification Gates (Topic 38).
Is it ready for Production? No.

Code can compile perfectly and pass all unit tests, but still be fundamentally flawed. It might contain an N+1 database query, or it might be completely unreadable to human developers.

**The Reviewer Agent** is a specialized LLM workflow that simulates a Senior Staff Engineer doing a Pull Request (PR) review on GitHub.

### The Two-Tier Architecture
1. **Tier 1 (The Coder):** Writes the feature, gets tests to pass, and submits a `git diff`.
2. **Tier 2 (The Reviewer):** Reads the diff. It has no tools to edit code. Its only tool is `leave_comment(line_number, comment)`.
3. **The Loop:** If the Reviewer leaves a comment, the Coder is woken back up to address the comment. The PR is only "Merged" when the Reviewer Agent explicitly calls the `approve_pr()` tool.

### Why this matters
By physically separating the Coder from the Reviewer into two different LLM calls with entirely different System Prompts (one focused on building, one focused on critiquing), you dramatically reduce logical hallucinations and ensure the code meets human-readable architectural standards.

## 2. Industry Standard Frameworks
- **Codeium / GitHub Copilot PR Review:** Native tools that auto-review PRs before human intervention.
- **Sweep.dev:** An open-source agent that creates and self-reviews its own Pull Requests.

## 3. The Worst-Case Scenarios 🚩

> [!CAUTION]
> **The Nitpick Death Spiral**
> The Reviewer says: "Change this variable name to `userId`." The Coder changes it. The Reviewer then says: "Actually, change it to `user_id`." They loop back and forth infinitely, wasting hundreds of dollars in API credits on trivial style preferences.
> **Production Fix:** A Reviewer Agent must be strictly prompted to *only* comment on Security, Architecture, or Logic bugs. Style issues (linting/formatting) must be handled deterministically by Prettier/ESLint in the Verification Gates (Topic 38), entirely banning the Reviewer Agent from discussing them.

## 4. Practice Lab
The `production_reviewer_agent.py` file demonstrates a two-tier Agent system where a Reviewer Agent blocks a PR from merging until a logic flaw is fixed by the Coder Agent.
