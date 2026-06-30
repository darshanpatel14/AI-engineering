# Topic 16: MCP Security & OAuth 2.1

## 1. High-Level Theory: Who is calling the Tool?
If you build a public MCP Server using SSE (Server-Sent Events) that allows AI Agents to check a user's bank balance, you have a massive problem.
How does the MCP Server know *which* user's bank balance to fetch?

You cannot just let the LLM pass the username in the tool call (`{"username": "darshan"}`). A hacker could just tell the LLM to pass someone else's username!

**MCP + OAuth 2.1** solves this.
When a user connects an AI Agent to your remote MCP Server, they must go through a standard OAuth flow.
1. The user logs in to your Server via a browser popup.
2. The Server issues an **Access Token** (JWT).
3. The AI Agent must attach this Access Token as a Bearer Token in the headers of every single MCP JSON-RPC HTTP request.

### Why this matters
When the Server receives a `tools/call` request for `get_bank_balance`, it ignores whatever the LLM says. It strictly decrypts the JWT Access Token, finds the `user_id` inside the token, and queries the database for *that* user. This makes unauthorized access cryptographically impossible.

## 2. Industry Standard Frameworks
- **OAuth 2.1 / OIDC:** The absolute gold standard for identity verification.
- **Auth0 / Clerk:** Identity providers that integrate perfectly with remote MCP Servers.

## 3. The Worst-Case Scenarios 🚩

> [!CAUTION]
> **The Token Leak via LLM**
> If you accidentally inject the actual JWT string into the LLM's prompt context (e.g., passing it in the tool description), the LLM might hallucinate and output the JWT to the user in plain text. If a hacker is using the chat interface, they just stole the token.
> **Production Fix:** Never let the LLM see the authentication tokens. The tokens must be handled entirely by the MCP Client wrapper (the networking layer) and injected into the HTTP headers *after* the LLM has generated the JSON tool call.

## 4. Practice Lab
The `production_mcp_oauth.py` file simulates an MCP Server verifying an incoming tool request by cryptographically checking the Bearer Token instead of trusting the LLM's payload.
