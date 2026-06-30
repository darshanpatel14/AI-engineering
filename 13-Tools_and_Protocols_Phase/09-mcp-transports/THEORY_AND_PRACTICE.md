# Topic 09: MCP Transports (stdio vs SSE)

## 1. High-Level Theory: How JSON-RPC travels
The Model Context Protocol (MCP) relies on JSON-RPC 2.0 to send messages between the Client (the AI) and the Server (the tools).
But *how* do those JSON strings physically travel? That is the **Transport Layer**.

MCP natively supports two distinct Transports:
1. **STDIO (Standard Input/Output):** Used for **Local** servers. The Client spawns the Server as a child process. They communicate by printing JSON to `stdout` and reading from `stdin`. It is lightning fast, highly secure (no open ports), and requires no networking.
2. **SSE (Server-Sent Events) over HTTP:** Used for **Remote** servers. The Client connects to a remote server over HTTP. The Server sends continuous updates via an SSE stream, and the Client sends commands back via standard HTTP POST requests. 

### Why this matters
If you want to give your local IDE (like Cursor) access to your local Postgres database, you use `stdio`. 
If you want to build a public MCP Server that any AI Agent in the world can connect to over the internet to check stock prices, you must use `SSE`.

## 2. Industry Standard Frameworks
- **Anthropic `@modelcontextprotocol/sdk`:** Natively provides `StdioServerTransport` and `SSEServerTransport` classes out of the box.

## 3. The Worst-Case Scenarios 🚩

> [!CAUTION]
> **The SSE Timeout Trap**
> SSE is unidirectional (Server -> Client). To send data back, the Client uses HTTP POST. If an MCP Tool takes 45 seconds to execute (e.g., a massive DB query), the HTTP POST request might hit a standard 30-second gateway timeout (e.g., Nginx or AWS API Gateway) and crash, breaking the MCP loop.
> **Production Fix:** For long-running tools over SSE, you must architect the server to return immediately with a `job_id`, and then push the final result down the SSE stream asynchronously when it finishes.

## 4. Practice Lab
The `production_mcp_transports.py` file simulates the fundamental difference in latency and network architecture between a local stdio transport and a remote SSE transport.
