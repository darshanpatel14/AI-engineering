import logging

# --- PREREQUISITES ---
# (We simulate the 3 Pillars of an MCP Server: Resources, Prompts, Tools)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class FullMCPServer:
    def get_resources(self):
        """Read-only data for context."""
        return [
            {"uri": "file:///logs/error.log", "name": "App Error Logs"},
            {"uri": "db://customers/active", "name": "Active Customers List"}
        ]
        
    def get_prompts(self):
        """Pre-written templates that tell the AI how to act."""
        return [
            {
                "name": "debug_production",
                "description": "A prompt that instructs the AI to debug the system.",
                "messages": [
                    {"role": "user", "content": "Read the file:///logs/error.log resource and figure out why the system crashed, then use the restart_server tool."}
                ]
            }
        ]
        
    def get_tools(self):
        """Executable functions."""
        return [
            {"name": "restart_server", "description": "Restarts the production server."}
        ]

def run_resources_prompts_demo():
    print("\n" + "=" * 50)
    print("🚀 MCP RESOURCES AND PROMPTS")
    print("=" * 50)
    
    server = FullMCPServer()
    
    logging.info("▶️ [CLIENT CONNECTS TO SERVER]")
    
    # 1. Sync Resources
    resources = server.get_resources()
    logging.info(f"   📥 Synced {len(resources)} Resources (Read-only data)")
    for r in resources:
        logging.info(f"      - {r['uri']}")
        
    # 2. Sync Prompts
    prompts = server.get_prompts()
    logging.info(f"\n   📥 Synced {len(prompts)} Prompts (Behavior templates)")
    logging.info(f"      - {prompts[0]['name']}: '{prompts[0]['messages'][0]['content']}'")
    
    # 3. Sync Tools
    tools = server.get_tools()
    logging.info(f"\n   📥 Synced {len(tools)} Tools (Executable actions)")
    logging.info(f"      - {tools[0]['name']}")

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("A well-designed MCP Server does not just expose Tools. It exposes the")
    print("Data (Resources) needed to use those tools, and the Instructions (Prompts)")
    print("on how to use them. This makes your MCP Server a fully self-contained")
    print("'Skill' that any AI can download and execute perfectly on day one.")

if __name__ == "__main__":
    print("\n=== TOPIC 13-10: RESOURCES AND PROMPTS ===\n")
    run_resources_prompts_demo()
