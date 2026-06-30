import logging

# --- PREREQUISITES ---
# (We simulate an MCP Gateway aggregating multiple servers)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class SimulatedMCPServer:
    def __init__(self, name: str, tool: str):
        self.name = name
        self.tool = tool

class MCPGateway:
    """The central hub that routes all traffic."""
    def __init__(self):
        self.registered_servers = []
        
    def register_server(self, server: SimulatedMCPServer):
        self.registered_servers.append(server)
        logging.info(f"   🌐 [GATEWAY]: Registered server '{server.name}'")
        
    def get_aggregated_tools(self):
        logging.info("\n   🌐 [GATEWAY]: Aggregating and namespacing tools...")
        final_tools = []
        for s in self.registered_servers:
            # We explicitly add the namespace prefix to avoid collisions!
            namespaced_tool = f"{s.name}_{s.tool}"
            final_tools.append(namespaced_tool)
            logging.info(f"      - Exposing: {namespaced_tool}")
        return final_tools
        
    def route_tool_call(self, requested_tool: str):
        logging.info(f"\n   🌐 [GATEWAY]: Routing request for '{requested_tool}'...")
        # Parse the namespace to figure out where to send it
        namespace, original_tool = requested_tool.split("_", 1)
        logging.info(f"      -> Forwarding to {namespace} server: execute({original_tool})")
        return "Success"

def run_gateway_demo():
    print("\n" + "=" * 50)
    print("🚀 MCP GATEWAYS & REGISTRIES")
    print("=" * 50)
    
    # 1. Stand up backend servers
    github_server = SimulatedMCPServer("github", "create_ticket")
    jira_server = SimulatedMCPServer("jira", "create_ticket")
    
    # 2. Register them to the Gateway
    gateway = MCPGateway()
    gateway.register_server(github_server)
    gateway.register_server(jira_server)
    
    # 3. Client connects to Gateway
    tools = gateway.get_aggregated_tools()
    
    # 4. Client executes a tool
    # Thanks to namespacing, there is no ambiguity!
    gateway.route_tool_call("jira_create_ticket")

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("In enterprise environments, you don't connect Agents directly to Tools.")
    print("You connect Agents to a Gateway. The Gateway namespaces tool names to")
    print("prevent collisions, aggregates schemas, and handles centralized rate")
    print("limiting. It allows you to hot-swap backend MCP servers without ever")
    print("restarting your frontend AI applications.")

if __name__ == "__main__":
    print("\n=== TOPIC 13-17: MCP GATEWAYS ===\n")
    run_gateway_demo()
