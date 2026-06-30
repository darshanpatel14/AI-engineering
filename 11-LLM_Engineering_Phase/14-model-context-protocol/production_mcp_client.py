import logging
import asyncio

# --- PREREQUISITES ---
# pip install mcp
# Note: To run a real MCP connection, you need an active MCP Server.
# This script mocks the Client-Side connection logic.

logging.basicConfig(level=logging.INFO, format='%(message)s')

# ==========================================
# ENTERPRISE COMPONENT: THE MCP CLIENT
# ==========================================
# In production, this client sits inside your LangChain or LangGraph Agent.
# It communicates with the external MCP Server via JSON-RPC.

class MockMCPClient:
    def __init__(self, server_url: str):
        self.server_url = server_url
        self.connected = False
        self.available_tools = []
        
    async def connect(self):
        logging.info(f"🔌 [MCP CLIENT] Connecting to server at {self.server_url} via HTTP/SSE...")
        await asyncio.sleep(1) # Simulate network latency
        self.connected = True
        logging.info("✅ Connection established!")
        
    async def discover_tools(self):
        if not self.connected:
            raise Exception("Must connect first")
            
        logging.info("🔍 [MCP CLIENT] Sending `mcp.list_tools` request...")
        await asyncio.sleep(0.5)
        
        # The Server responds with a JSON array of tools
        self.available_tools = [
            {"name": "read_github_repo", "description": "Reads files from a repository"},
            {"name": "execute_postgres_query", "description": "Runs SQL against the database"}
        ]
        
        for tool in self.available_tools:
            logging.info(f"   Discovered Tool: {tool['name']}")
            
    async def execute_tool(self, tool_name: str, args: dict):
        logging.info(f"\n🚀 [MCP CLIENT] Sending `mcp.call_tool` request -> {tool_name}({args})")
        await asyncio.sleep(1)
        
        # [WORST CASE MITIGATION]: If the arguments don't match the schema, 
        # the Server will reject it. The Client must handle the error gracefully!
        if tool_name == "execute_postgres_query":
            if "DROP" in args.get("query", "").upper():
                return "ERROR: Server rejected query. Unauthorized."
            return "Result: [1, 'Alice', 'Engineering']"
        return "Success"

async def run_mcp_client_demo():
    """Demonstrates how an AI Agent discovers and uses tools via MCP."""
    client = MockMCPClient("http://internal-mcp-server.acme.corp/sse")
    
    # 1. Connect
    await client.connect()
    
    # 2. Discover (The Agent learns what it can do)
    await client.discover_tools()
    
    # 3. Execute (The Agent decides to use a tool)
    result = await client.execute_tool(
        tool_name="execute_postgres_query",
        args={"query": "SELECT * FROM employees"}
    )
    
    print("\n" + "=" * 50)
    print("📈 MCP EXECUTION RESULT")
    print("=" * 50)
    print(result)
    
    # Simulating a dangerous request that the Server will block
    dangerous_result = await client.execute_tool(
        tool_name="execute_postgres_query",
        args={"query": "DROP TABLE employees"}
    )
    print(f"\n⚠️ Dangerous Action Result: {dangerous_result}")

if __name__ == "__main__":
    print("\n=== TOPIC 14: MODEL CONTEXT PROTOCOL (MCP) ===\n")
    asyncio.run(run_mcp_client_demo())
