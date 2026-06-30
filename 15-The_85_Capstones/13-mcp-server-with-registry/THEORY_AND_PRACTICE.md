# Capstone 13: Model Context Protocol (MCP) Server

## 1. High-Level Theory: The Plugin Problem
Before 2024, if you wanted to connect an AI Agent to a Postgres database, you had to write a custom LangChain `@tool`. If you then switched to an AutoGen Agent, you had to rewrite that tool for AutoGen. If you switched to LlamaIndex, you rewrote it again. 

This `N x M` integration problem is why Anthropic created the **Model Context Protocol (MCP)**.
MCP is the "USB-C" port for AI Agents.

### How MCP Works
Instead of writing tools inside your Agent's python script, you build a standalone **MCP Server**. 
This server registers its tools (e.g., `execute_sql_query`) and its resources (e.g., `database_schema.txt`).
Any MCP-compatible client (like the Claude Desktop App, or a custom LangChain script) can connect to this server over standard Input/Output (`stdio`) or HTTP/SSE. The Agent instantly discovers all the tools and can call them seamlessly, regardless of what framework the Agent was written in.

## 2. Industry Frameworks: `mcp` SDK
We use the official Python `mcp` SDK (or wrappers like `fastmcp`) to build the server, which handles all the JSON-RPC serialization automatically.

## 3. The Worst-Case Scenarios 🚩

> [!CAUTION]
> **The Unauthorized stdio Exploit**
> If you run a local MCP Server over `stdio` (Standard Input/Output) and an external agent connects to it, that agent has full access to the process environment. If your MCP Server exposes a tool like `run_bash_command`, a malicious agent could format a JSON-RPC request that executes `rm -rf /` on the machine hosting the server.
> **Production Fix:** MCP Servers must strictly validate all JSON-RPC arguments against rigid Pydantic schemas. Destructive tools MUST require a human-in-the-loop approval step before executing the payload.

> [!WARNING]
> **Schema Drift**
> If your database schema changes, but your MCP Server's `get_schema` resource is hardcoded, the LLM will generate invalid SQL queries.
> **Production Fix:** The MCP Server should dynamically query the Database Information Schema every time the `get_schema` resource is requested by an Agent, ensuring the AI always has the latest table structures.

## 4. Practice Lab
The `production_mcp_server.py` file demonstrates how to build a FastMCP server that exposes a database querying tool. An external agent can connect to this file and instantly inherit its capabilities.
