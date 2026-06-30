# Topic 13: MCP Async Tasks & Progress

## 1. High-Level Theory: Don't Freeze the AI
If an AI Agent calls a tool like `get_weather`, it takes 1 second. The AI waits, gets the answer, and keeps talking.
But what if the AI calls a tool like `train_machine_learning_model`? That might take 3 hours!

If the MCP Server just blocks the HTTP connection for 3 hours, the connection will time out, the AI Agent will crash, and the user will think the system is broken.

**MCP Async Tasks** solve this using the Notification Protocol.
When the AI calls a long-running tool, the MCP Server instantly returns: `{"status": "accepted", "job_id": "123"}`.
The AI Agent is now free to do other things or talk to the user.
Meanwhile, the MCP Server uses `notifications/progress` to send continuous updates to the Client. Once finished, it sends `notifications/completed`.

### Why this matters
This is the only way to build Agents that can handle complex, real-world tasks (like scraping 10,000 webpages, compiling massive codebases, or running long database migrations).

## 2. Industry Standard Frameworks
- **Anthropic MCP SDK:** Natively supports sending and receiving progress notifications over SSE or stdio.

## 3. The Worst-Case Scenarios 🚩

> [!CAUTION]
> **The Silent Failure**
> If your Server accepts a 3-hour job but fails at hour 2, and you forgot to implement a `notifications/error` payload, the AI Agent will wait forever for a job that is already dead.
> **Production Fix:** Always wrap long-running MCP tools in a `try/catch` block. Ensure the `catch` block explicitly fires a notification back to the Client so the AI knows the task failed and can inform the user.

## 4. Practice Lab
The `production_mcp_async.py` file simulates the Async Job pattern, demonstrating how a server instantly releases the connection and relies on background notifications to keep the AI updated.
