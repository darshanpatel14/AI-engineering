# Topic 10: MCP Resources & Prompts

## 1. High-Level Theory: Beyond just Tools
Most developers assume MCP is just about providing Tools (functions the AI can execute, like `git_commit` or `delete_user`).
But MCP also provides two other massive capabilities: **Resources** and **Prompts**.

### 1. Resources (The Data Layer)
A Resource is read-only data that the MCP Server exposes to the Client. 
Instead of forcing the LLM to call a `read_file` tool, the Server can proactively expose a Resource URI like `file:///Users/app/logs.txt` or `postgres://db/customers`. 
The AI Agent can read this data to gain context *before* deciding what tools to call.

### 2. Prompts (The Template Layer)
An MCP Server can expose pre-written prompt templates.
If you build an MCP Server for your HR Software, you can expose a Prompt called `onboard_employee`. 
When the user clicks "Onboard Employee" in the UI, the UI asks the MCP Server for the `onboard_employee` prompt, which returns: *"You are an HR bot. Please look at the `postgres://db/users` Resource, and use the `send_welcome_email` Tool."*

### Why this matters
By combining Resources, Tools, and Prompts, an MCP Server becomes a fully self-contained "Agent in a Box". The Client doesn't need to know *anything* about HR. It just downloads the Prompt, reads the Resources, and executes the Tools.

## 2. Industry Standard Frameworks
- **Anthropic MCP SDK:** Natively supports `server.setRequestHandler(ListResourcesRequestSchema, ...)` and `ListPromptsRequestSchema`.

## 3. The Worst-Case Scenarios 🚩

> [!CAUTION]
> **The Context Window Saturation via Resources**
> If you expose a massive 500MB database table as an MCP Resource, and the AI Agent tries to read it into its context window, it will instantly crash with a Token Limit Error.
> **Production Fix:** MCP Resources must be paginated or strictly filtered. Expose Resources as granular URIs (e.g., `db://users/id/123`), not as massive dumps (`db://users/all`).

## 4. Practice Lab
The `production_resources_prompts.py` file demonstrates how an MCP Server exposes all three pillars (Resources, Prompts, Tools) to completely configure an AI Agent's behavior.
