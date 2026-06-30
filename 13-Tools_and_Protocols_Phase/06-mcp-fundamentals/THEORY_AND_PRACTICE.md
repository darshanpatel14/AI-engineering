# Topic 06: MCP (Model Context Protocol) Fundamentals

## 1. High-Level Theory: The Universal USB Plug for AI
Before 2024, if you wanted your AI Agent to talk to Github, you had to write custom Python/JS code to hit the Github API, parse the JSON, define the tool schema, and feed it to your LLM. If you wanted it to talk to Slack, you had to do the exact same thing again. Every developer was reinventing the wheel.

Anthropic introduced the **Model Context Protocol (MCP)**.
MCP is an open standard that acts like a "Universal USB Plug" for AI Agents.

### How it works:
Instead of hardcoding APIs into your app, developers build standalone **MCP Servers**. 
An MCP Server exposes three things over a standard protocol (stdio or SSE):
1. **Resources:** Read-only data (like reading a local file or database table).
2. **Tools:** Executable functions (like `git_commit` or `send_slack_message`).
3. **Prompts:** Pre-written prompt templates.

Your AI Agent (the **MCP Client**) just "plugs into" the MCP Server. The Server automatically hands your Agent all the tools, descriptions, and schemas. You write zero integration code!

## 2. Industry Standard Frameworks
- **Anthropic MCP SDK:** Available natively in Python and TypeScript.
- **Claude Desktop:** Natively supports plugging in local MCP servers.
- **Cursor / Windsurf:** Modern AI IDEs natively support MCP.

## 3. The Worst-Case Scenarios 🚩

> [!CAUTION]
> **The Sandbox Escape**
> If you plug an AI Agent into an MCP Server that exposes a `run_terminal_command` tool, the AI can physically execute `rm -rf /` on your machine.
> **Production Fix:** MCP Servers run locally on your machine. You must treat them exactly like downloading random `.exe` or `.sh` files from the internet. Never run an untrusted MCP server, and always ensure critical tools require a "Human-in-the-Loop" approval step before execution.

## 4. Practice Lab
The `production_mcp_intro.py` file simulates the fundamental handshake between an MCP Server (which holds the tools) and an MCP Client (which requests the tools).
