# Topic 18: MCP Auth (Production Implementation)

## 1. High-Level Theory: Securing the Handshake
In Topic 16, we learned that Remote MCP Servers require an OAuth JWT token to execute tools.
But how does the AI Agent *get* that token in the first place?

**The Production Auth Flow:**
1. The user asks the AI to "Get my private data."
2. The AI Agent reaches out to the MCP Server Gateway.
3. The Server replies with an HTTP 401 Unauthorized, but includes an `auth_url` in the error payload.
4. The AI Agent pauses its execution and renders a "Please Log In" button in the chat UI, pointing to the `auth_url`.
5. The user clicks it, completes the standard web OAuth flow, and the resulting JWT is stored in the UI's session state.
6. The AI Agent resumes execution, this time attaching `Authorization: Bearer <JWT>` to the MCP JSON-RPC call.

### Why this matters
This exact flow allows AI platforms (like ChatGPT or Claude) to securely connect to 3rd-party services (like your Google Drive) without the AI platform ever seeing your password. The AI platform just holds the temporary token.

## 2. Industry Standard Frameworks
- **NextAuth / Auth.js:** Essential for managing the UI session state in an AI Chat app.
- **OIDC (OpenID Connect):** The underlying protocol used for these handshakes.

## 3. The Worst-Case Scenarios 🚩

> [!CAUTION]
> **The Refresh Token Vulnerability**
> If you store an OAuth Refresh Token inside the AI Agent's memory state, and the LLM is hijacked via Prompt Injection (Topic 15), the hacker can trick the LLM into printing out the refresh token, granting the hacker permanent access to the user's account.
> **Production Fix:** LLMs should NEVER have access to tokens. The LLM simply outputs a JSON string `{"tool": "get_data"}`. Your secure backend server intercepts that JSON, retrieves the JWT from the secure HttpOnly cookie session, attaches it to the header, and forwards the request to the MCP server.

## 4. Practice Lab
The `production_mcp_auth.py` file simulates the backend interception pattern, showing how the developer's wrapper code handles the JWT injection so the LLM remains completely ignorant of the security tokens.
