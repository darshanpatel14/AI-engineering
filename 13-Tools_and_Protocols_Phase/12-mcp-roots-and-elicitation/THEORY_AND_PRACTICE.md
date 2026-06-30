# Topic 12: MCP Roots & Context Elicitation

## 1. High-Level Theory: Where am I?
When you plug an MCP Server into your IDE (like Cursor) or Claude Desktop, the MCP Server is running in the background on your computer.
But the Server doesn't actually know *which folder* the user is currently looking at in their UI.

**MCP Roots** solve this. 
A Root is a directory URI (e.g., `file:///Users/darshan/project`) that the Client explicitly shares with the Server. 
It defines the "Workspace Boundary".

### How it works
1. The MCP Server asks the Client: "What are your Roots?" (`roots/list`).
2. The Client replies: "The user is currently working inside `/Users/darshan/AI engineering`."
3. The Server now knows it should *only* search for files or execute tools inside that specific folder.

This prevents the MCP Server from accidentally scanning the user's entire hard drive or making modifications outside the intended workspace.

## 2. Industry Standard Frameworks
- **Anthropic MCP SDK:** Natively supports `ListRootsRequestSchema`.

## 3. The Worst-Case Scenarios 🚩

> [!CAUTION]
> **The Path Traversal Attack**
> Even if the Client tells the Server the Root is `/project`, a poorly written MCP Server might accept a tool call like `read_file(path="../../etc/passwd")` and blindly execute it, escaping the Root boundary and stealing passwords.
> **Production Fix:** If your MCP Server reads or writes files, you must strictly validate all incoming file paths. You must resolve the absolute path and assert that it strictly `startsWith()` the defined Root URI.

## 4. Practice Lab
The `production_roots.py` file simulates the `roots/list` handshake, showing how a Server uses the Root URI to sandbox its operations.
