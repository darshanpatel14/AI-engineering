import logging

# --- PREREQUISITES ---
# (We simulate the MCP Handshake Protocol between a Client and Server)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class SimulatedMCPServer:
    """The Server holds the tools. It acts like a USB peripheral."""
    def __init__(self):
        self.server_name = "github-mcp-server"
        self.tools = [
            {"name": "get_repo_issues", "description": "Fetches issues from a github repo."},
            {"name": "create_pull_request", "description": "Creates a new PR."}
        ]
        
    def handle_request(self, protocol_message: dict):
        # Respond to standard MCP Protocol requests
        if protocol_message["method"] == "tools/list":
            logging.info(f"   🖥️ [SERVER]: Client requested tools. Sending {len(self.tools)} tools.")
            return {"tools": self.tools}
        elif protocol_message["method"] == "tools/call":
            logging.info(f"   🖥️ [SERVER]: Executing tool '{protocol_message['params']['name']}'...")
            return {"content": [{"type": "text", "text": "Successfully executed!"}]}

class SimulatedMCPClient:
    """The Client is your AI Agent. It plugs into the Server."""
    def connect_to_server(self, server: SimulatedMCPServer):
        logging.info("   🤖 [CLIENT]: Connecting to MCP Server...")
        
        # 1. The Handshake: Give me your tools!
        response = server.handle_request({"method": "tools/list"})
        available_tools = response["tools"]
        logging.info(f"   🤖 [CLIENT]: Awesome, I automatically learned {len(available_tools)} new tools without any custom coding!")
        
        # 2. Execution: Run one of the tools I just learned
        server.handle_request({
            "method": "tools/call",
            "params": {"name": "get_repo_issues"}
        })

def run_mcp_intro_demo():
    print("\n" + "=" * 50)
    print("🚀 MCP FUNDAMENTALS (THE UNIVERSAL PLUG)")
    print("=" * 50)
    
    server = SimulatedMCPServer()
    client = SimulatedMCPClient()
    
    client.connect_to_server(server)

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("Before MCP, if you wanted your AI to talk to Jira, Slack, and Github,")
    print("you had to spend 3 weeks writing custom API wrappers for all of them.")
    print("With MCP, you just install the 'Jira MCP Server' and 'Slack MCP Server'.")
    print("Your AI Agent (the Client) queries the Servers, instantly learns how to")
    print("use their tools via the protocol, and can use them immediately. It is")
    print("the 'Plug and Play' era of AI tooling.")

if __name__ == "__main__":
    print("\n=== TOPIC 13-06: MCP FUNDAMENTALS ===\n")
    run_mcp_intro_demo()
