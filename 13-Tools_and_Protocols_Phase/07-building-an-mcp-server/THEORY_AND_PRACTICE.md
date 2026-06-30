# Topic 07: Building an MCP Server

## 1. High-Level Theory: Exposing your App to AI
If you are building a SaaS product (e.g., a custom CRM), you want AI Agents (like Claude Desktop) to be able to talk to your CRM.
You do this by building an **MCP Server**.

An MCP Server is incredibly lightweight. You use the official Anthropic SDK (`@modelcontextprotocol/sdk` in Node.js, or `mcp` in Python).
You define:
1. **The Transport:** Usually `stdio` (standard input/output) for local apps, or `SSE` (Server-Sent Events) for remote servers over HTTP.
2. **The Handlers:** You write decorators (Python) or `.setRequestHandler` (JS) to tell the server what tools and resources it has.

### The Code Structure (JS/TS Example)
```typescript
server.setRequestHandler(ListToolsRequestSchema, async () => {
  return { tools: [{ name: "get_customers", description: "..." }] };
});

server.setRequestHandler(CallToolRequestSchema, async (request) => {
  if (request.params.name === "get_customers") {
    const data = await myDB.query("...");
    return { content: [{ type: "text", text: data }] };
  }
});
```

## 2. Industry Standard Frameworks
- **FastMCP (Python):** A highly abstracted library (built like FastAPI) that makes building MCP servers in Python take 3 lines of code.
- **Anthropic TypeScript SDK:** The standard for Node.js servers.

## 3. The Worst-Case Scenarios 🚩

> [!CAUTION]
> **The Print Statement Death**
> If you are running an MCP Server locally using `stdio` (Standard I/O), the entire protocol relies on passing JSON strings back and forth through the terminal stdout. If your code does `print("Debugging DB connection")` or `console.log("here")`, you will corrupt the JSON stream and crash the entire MCP protocol instantly.
> **Production Fix:** When building `stdio` MCP servers, route ALL of your logging to `stderr` (Standard Error) or write to a local `.log` file. NEVER write to `stdout`.

## 4. Practice Lab
The `production_mcp_server.py` file demonstrates how to build a basic FastMCP-style server, showing how tools are registered and exposed.
