# Topic 14: Model Context Protocol (MCP)

## 1. High-Level Theory: USB for AI
Historically, if you wanted your LLM to connect to GitHub, you had to read the GitHub API docs, write custom code to fetch PRs, define a JSON schema for that specific code, and pass it to the LLM via Function Calling. If you then wanted to connect to Slack, you had to write custom Slack code.

**Model Context Protocol (MCP)** changes everything. It is an open-source standard created by Anthropic.
Think of MCP like a USB-C cable for AI. 

Instead of writing custom code, you just plug your LLM into an "MCP Server". The MCP server automatically exposes all its data and tools to the LLM in a standardized format. There are already hundreds of pre-built MCP servers for GitHub, Slack, PostgreSQL, Google Drive, etc.

### The Architecture:
- **MCP Client (The LLM App):** Claude Desktop, Cursor IDE, or your custom application.
- **MCP Server (The Tool Provider):** A lightweight Node.js/Python server that securely holds your API keys and connects to a specific service (like Jira).

## 2. Industry Standard Frameworks
- **Anthropic MCP SDK:** Available in both TypeScript and Python. Allows you to easily build your own MCP servers to expose your company's private databases to Cursor or Claude.

## 3. The Worst-Case Scenarios 🚩

> [!CAUTION]
> **The Skeleton Key Vulnerability**
> If you connect Claude to a PostgreSQL MCP Server, Claude now has whatever permissions the MCP Server has. If the MCP Server connects using a Root/Admin database user, the LLM can literally `DROP TABLE users;` if prompt-injected.
> **Production Fix:** MCP Servers must use strict Principle of Least Privilege. Only give the MCP Server read-only API keys unless absolutely necessary.

## 4. Practice Lab
The `production_mcp.py` file simulates the standardized handshake between an LLM Client and an MCP Server.
