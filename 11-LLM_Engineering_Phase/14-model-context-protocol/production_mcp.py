import logging

# --- PREREQUISITES ---
# (We simulate the Model Context Protocol (MCP) Client/Server Handshake)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class SimulatedMCPServer:
    """
    A standalone server that connects to a specific service (e.g., GitHub).
    It exposes Tools and Resources in a standardized format.
    """
    def __init__(self, name: str):
        self.name = name
        
    def handshake(self) -> dict:
        """The LLM Client asks the Server: 'What can you do?'"""
        logging.info(f"   🔌 [MCP SERVER '{self.name}']: Replying to handshake...")
        return {
            "protocol_version": "1.0",
            "tools": [
                {"name": "get_pr", "description": "Fetches a Pull Request"},
                {"name": "merge_pr", "description": "Merges a Pull Request"}
            ]
        }
        
    def execute_tool(self, tool_name: str, args: dict):
        logging.info(f"   ⚙️ [MCP SERVER '{self.name}']: Executing tool '{tool_name}'...")
        if tool_name == "get_pr":
            return {"status": "success", "data": "PR #123: Fix typo in Readme"}
        return {"status": "error", "message": "Unknown tool"}

class SimulatedMCPClient:
    """
    The LLM Application (like Cursor or Claude Desktop).
    It doesn't know anything about GitHub. It just knows how to talk MCP.
    """
    def __init__(self):
        self.connected_servers = []
        self.available_tools = []
        
    def connect_to_server(self, server: SimulatedMCPServer):
        logging.info(f"\n▶️ [MCP CLIENT]: Connecting to new MCP Server: {server.name}")
        
        # Standardized Handshake! The Client automatically learns all tools.
        server_capabilities = server.handshake()
        
        for tool in server_capabilities["tools"]:
            self.available_tools.append(tool["name"])
            
        self.connected_servers.append(server)
        logging.info(f"   ✅ [MCP CLIENT]: Successfully learned tools: {server_capabilities['tools']}")

def run_mcp_demo():
    print("\n" + "=" * 50)
    print("🚀 MODEL CONTEXT PROTOCOL (MCP)")
    print("=" * 50)
    
    # 1. We spin up a generic GitHub MCP Server
    github_server = SimulatedMCPServer("GitHub_Integration")
    
    # 2. Our LLM App connects to it
    llm_app = SimulatedMCPClient()
    llm_app.connect_to_server(github_server)
    
    # 3. The LLM decides to use one of the newly discovered tools
    logging.info("\n▶️ [LLM DECISION]: 'I need to check a PR.'")
    if "get_pr" in llm_app.available_tools:
        result = github_server.execute_tool("get_pr", {"pr_number": 123})
        logging.info(f"   📥 [DATA RECEIVED]: {result['data']}")

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("Before MCP, connecting an LLM to 5 different SaaS platforms meant")
    print("writing 5 different custom integration layers. MCP acts as a universal")
    print("standard. By running open-source MCP Servers on your machine, your")
    print("LLM client (like Cursor) can instantly perform a handshake and gain")
    print("secure access to GitHub, Postgres, Slack, and Google Drive without")
    print("you writing a single line of integration code.")

if __name__ == "__main__":
    print("\n=== TOPIC 11-14: MCP ===\n")
    run_mcp_demo()
