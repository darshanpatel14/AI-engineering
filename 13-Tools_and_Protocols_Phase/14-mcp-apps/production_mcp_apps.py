import logging

# --- PREREQUISITES ---
# (We simulate an AI Agent using MCP Tools to control a Frontend UI)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class SimulatedReactApp:
    """Simulates a Frontend Application with State."""
    def __init__(self):
        self.state = {
            "theme": "light",
            "sidebar_open": True,
            "current_view": "dashboard"
        }
        
    def render(self):
        logging.info(f"   💻 [UI RENDERED]: Theme={self.state['theme'].upper()} | Sidebar={'OPEN' if self.state['sidebar_open'] else 'CLOSED'} | View={self.state['current_view'].upper()}")

class FrontendMCPServer:
    """An MCP Server embedded in the App that exposes UI controllers as tools."""
    def __init__(self, react_app: SimulatedReactApp):
        self.app = react_app
        
    def handle_tool(self, tool_name: str, args: dict):
        if tool_name == "set_theme":
            self.app.state["theme"] = args["theme"]
            return "Theme updated."
        elif tool_name == "navigate":
            self.app.state["current_view"] = args["view"]
            return "Navigated successfully."

def run_mcp_apps_demo():
    print("\n" + "=" * 50)
    print("🚀 MCP APPS (AI CONTROLLING THE UI)")
    print("=" * 50)
    
    app = SimulatedReactApp()
    server = FrontendMCPServer(app)
    
    logging.info("▶️ [INITIAL STATE]")
    app.render()
    
    # User prompts the AI
    logging.info("\n👤 [USER]: 'This screen is too bright. Also take me to the settings page.'")
    logging.info("🧠 [LLM]: Calling multiple tools to manipulate the UI...")
    
    # LLM executes tools
    server.handle_tool("set_theme", {"theme": "dark"})
    server.handle_tool("navigate", {"view": "settings"})
    
    logging.info("\n▶️ [NEW STATE AFTER AI EXECUTION]")
    app.render()

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("MCP isn't just for backend tasks. By exposing your React/Vue state dispatchers")
    print("as MCP Tools, you give the AI Agent the ability to physically control")
    print("the application interface. The user says 'Sort this table by date', and")
    print("the AI calls the 'sort_table' tool, instantly re-rendering the UI.")

if __name__ == "__main__":
    print("\n=== TOPIC 13-14: MCP APPS ===\n")
    run_mcp_apps_demo()
