import logging

# --- PREREQUISITES ---
# (We simulate the Gateway Aggregation and Namespace Prefixing)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class MockDownstreamServer:
    def __init__(self, name: str, tools: list[str]):
        self.name = name
        self.tools = tools
        
    def execute(self, tool_name: str) -> str:
        logging.info(f"      [{self.name} Server]: Executing '{tool_name}'...")
        return f"Data from {self.name}"

class MCPGateway:
    """An Enterprise API Gateway for MCP Servers."""
    def __init__(self):
        self.registry = {}
        self.aggregated_tools = []
        
    def register_server(self, server: MockDownstreamServer):
        """Registers a downstream server and applies Namespace Prefixing."""
        prefix = server.name.lower()
        self.registry[prefix] = server
        
        for tool in server.tools:
            # [ENTERPRISE COMPONENT]: Namespace Prefixing prevents collisions!
            prefixed_tool_name = f"{prefix}__{tool}"
            self.aggregated_tools.append(prefixed_tool_name)
            
        logging.info(f"   🌐 [GATEWAY]: Registered server '{server.name}'. Mapped {len(server.tools)} tools.")

    def handle_tools_list(self) -> list[str]:
        return self.aggregated_tools
        
    def handle_tools_call(self, requested_tool: str) -> str:
        logging.info(f"   🌐 [GATEWAY]: Intercepted 'tools/call' for '{requested_tool}'")
        
        # 1. Parse the namespace prefix
        if "__" not in requested_tool:
            return "ERROR: Tool must be prefixed by the Gateway."
            
        prefix, original_tool_name = requested_tool.split("__", 1)
        
        # 2. Route to the correct downstream server
        downstream_server = self.registry.get(prefix)
        if not downstream_server:
            return f"ERROR: No server found for namespace '{prefix}'"
            
        logging.info(f"   🌐 [GATEWAY]: Routing to downstream server '{downstream_server.name}'...")
        
        # 3. Execute without the prefix
        return downstream_server.execute(original_tool_name)

def run_gateway_demo():
    """Demonstrates MCP Gateways and Namespace Collisions."""
    
    print("\n" + "=" * 50)
    print("🚀 MCP GATEWAYS & NAMESPACE PREFIXING")
    print("=" * 50)
    
    # 1. We have two independent teams who built MCP servers.
    # Notice they BOTH named their tool "get_user_info" (A collision!)
    hr_server = MockDownstreamServer("HR", tools=["get_user_info", "onboard_employee"])
    finance_server = MockDownstreamServer("Finance", tools=["get_user_info", "pay_invoice"])
    
    # 2. The Gateway aggregates them safely
    gateway = MCPGateway()
    gateway.register_server(hr_server)
    gateway.register_server(finance_server)
    
    # 3. The Agent Client connects to the Gateway (1 connection instead of 2)
    logging.info("\n▶️ [AGENT CLIENT]: Fetching tools from Gateway...")
    agent_tools = gateway.handle_tools_list()
    logging.info(f"   🤖 [AGENT]: I see these tools: {agent_tools}")
    
    # 4. Agent calls the Finance specific tool
    logging.info("\n▶️ [AGENT CLIENT]: Calling 'finance__get_user_info'...")
    result = gateway.handle_tools_call("finance__get_user_info")
    logging.info(f"   ✅ [AGENT RESULT]: {result}")
    
    print("\n" + "=" * 50)
    print("📈 ARCHITECTURE TAKEAWAY")
    print("=" * 50)
    print("A Gateway drastically simplifies the Client architecture (only 1 connection).")
    print("By using `__` prefixing, we solve the M x N collision problem for good.")

if __name__ == "__main__":
    print("\n=== TOPIC 13-17: MCP GATEWAYS ===\n")
    run_gateway_demo()
