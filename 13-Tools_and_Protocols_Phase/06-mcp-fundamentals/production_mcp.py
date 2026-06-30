import logging
import json

# --- PREREQUISITES ---
# (We simulate the MCP JSON-RPC protocol fundamentally)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class MockMCPServer:
    """A simulated MCP Server exposing tools over the standard protocol."""
    
    def handle_request(self, request_payload: str) -> str:
        req = json.loads(request_payload)
        method = req.get("method")
        
        # 1. The Discovery Phase
        if method == "tools/list":
            logging.info("   [SERVER]: Received 'tools/list'. Broadcasting available tools...")
            return json.dumps({
                "jsonrpc": "2.0",
                "id": req["id"],
                "result": {
                    "tools": [
                        {
                            "name": "read_postgres_table",
                            "description": "Reads top 10 rows from a given Postgres table.",
                            "inputSchema": {
                                "type": "object",
                                "properties": {
                                    "table_name": {"type": "string"}
                                },
                                "required": ["table_name"]
                            }
                        }
                    ]
                }
            })
            
        # 2. The Execution Phase
        elif method == "tools/call":
            tool_name = req["params"]["name"]
            arguments = req["params"]["arguments"]
            logging.info(f"   [SERVER]: Received 'tools/call' for '{tool_name}' with args {arguments}...")
            
            # (In reality, we query the real database here)
            return json.dumps({
                "jsonrpc": "2.0",
                "id": req["id"],
                "result": {
                    "content": [
                        {"type": "text", "text": "Row 1: id=1, user=admin"}
                    ]
                }
            })

class MockMCPClient:
    """A simulated MCP Client (like an Agent) discovering tools."""
    
    def __init__(self, server: MockMCPServer):
        self.server = server
        self.discovered_tools = []
        
    def initialize_connection(self):
        logging.info("   [CLIENT]: Sending 'tools/list' request to Server...")
        req = {"jsonrpc": "2.0", "id": 1, "method": "tools/list"}
        res = json.loads(self.server.handle_request(json.dumps(req)))
        
        self.discovered_tools = res["result"]["tools"]
        logging.info(f"   ✅ [CLIENT SUCCESS]: Dynamically loaded {len(self.discovered_tools)} tools into Agent memory!")
        
    def execute_tool(self, name: str, args: dict):
        logging.info(f"\n   [CLIENT]: Sending 'tools/call' execution request to Server...")
        req = {
            "jsonrpc": "2.0", 
            "id": 2, 
            "method": "tools/call",
            "params": {"name": name, "arguments": args}
        }
        res = json.loads(self.server.handle_request(json.dumps(req)))
        logging.info(f"   ✅ [CLIENT SUCCESS]: Received Tool Result: {res['result']['content'][0]['text']}")


def run_mcp_fundamentals_demo():
    """Demonstrates the fundamental MCP Client-Server handshake."""
    
    print("\n" + "=" * 50)
    print("🚀 MODEL CONTEXT PROTOCOL (MCP) FUNDAMENTALS")
    print("=" * 50)
    
    server = MockMCPServer()
    client = MockMCPClient(server)
    
    # 1. The Client connects to the Server and discovers the tools automatically
    # (No hardcoding schemas in the Agent codebase!)
    client.initialize_connection()
    
    # 2. The Agent decides to use the tool
    client.execute_tool("read_postgres_table", {"table_name": "users"})
    
    print("\n" + "=" * 50)
    print("📈 ARCHITECTURE TAKEAWAY")
    print("=" * 50)
    print("Because the Schema is served dynamically by the Server, ANY agent framework")
    print("that implements the MCP Client protocol can instantly use this Postgres database!")

if __name__ == "__main__":
    print("\n=== TOPIC 13-06: MCP FUNDAMENTALS ===\n")
    run_mcp_fundamentals_demo()
