import logging
import json

# --- PREREQUISITES ---
# (We simulate building a custom MCP Server for a fake CRM)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class FastMCPServer:
    """
    Simulates a framework like FastMCP for Python (or the TS SDK for Node).
    """
    def __init__(self, name: str):
        self.name = name
        self.tool_registry = {}
        
    def tool(self, name: str, description: str):
        """Decorator to register a tool easily."""
        def decorator(func):
            self.tool_registry[name] = {
                "func": func,
                "schema": {"name": name, "description": description}
            }
            return func
        return decorator
        
    def handle_incoming_stdio(self, raw_json: str):
        """Simulates receiving a JSON RPC call over stdio."""
        logging.info(f"   [STDIO IN]: {raw_json}")
        request = json.loads(raw_json)
        
        if request["method"] == "tools/list":
            tools_list = [t["schema"] for t in self.tool_registry.values()]
            response = json.dumps({"result": {"tools": tools_list}})
            
            logging.info(f"   [STDIO OUT]: {response}")
            return response
            
        elif request["method"] == "tools/call":
            tool_name = request["params"]["name"]
            func = self.tool_registry[tool_name]["func"]
            
            # Execute the actual code
            result = func()
            
            response = json.dumps({"result": {"content": [{"text": result}]}})
            logging.info(f"   [STDIO OUT]: {response}")
            return response

def run_server_demo():
    print("\n" + "=" * 50)
    print("🚀 BUILDING AN MCP SERVER")
    print("=" * 50)
    
    app = FastMCPServer("My_Custom_CRM")
    
    # Building tools is as easy as adding a decorator!
    @app.tool("get_top_clients", "Returns a list of the highest paying clients.")
    def get_top_clients():
        return "1. Acme Corp ($50k), 2. Global Inc ($30k)"
        
    logging.info("▶️ [SERVER ONLINE - WAITING FOR CLAUDE DESKTOP]")
    
    # Claude Desktop asks for the tools
    app.handle_incoming_stdio('{"method": "tools/list"}')
    print("\n")
    
    # Claude Desktop decides to use the tool
    app.handle_incoming_stdio('{"method": "tools/call", "params": {"name": "get_top_clients"}}')

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("Building an MCP Server is just writing an API. Instead of REST/GraphQL,")
    print("you use the MCP JSON-RPC protocol. By wrapping your internal business")
    print("logic in an MCP Server, any AI Agent in the world (that supports MCP)")
    print("can instantly connect to your systems and start doing work for you.")

if __name__ == "__main__":
    print("\n=== TOPIC 13-07: BUILDING AN MCP SERVER ===\n")
    run_server_demo()
