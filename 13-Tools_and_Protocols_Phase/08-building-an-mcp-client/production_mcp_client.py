import logging

# --- PREREQUISITES ---
# (We simulate an AI Agent acting as an MCP Client)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class SimulatedLLM:
    def decide_tool(self, user_prompt: str, available_tools: list):
        # The LLM knows what tools are available because the Client synced them!
        if len(available_tools) > 0:
            return {"call": available_tools[0]["name"]}
        return None

class MCPClientAgent:
    """Simulates LangChain or Vercel AI SDK acting as an MCP Client."""
    def __init__(self, llm: SimulatedLLM):
        self.llm = llm
        self.connected_server = None
        self.synced_tools = []
        
    def connect(self, server_endpoint: str):
        logging.info(f"   🔌 [MCP CLIENT]: Spawning child process for '{server_endpoint}'...")
        # Simulate connecting and fetching tools
        self.synced_tools = [{"name": "postgres_query", "desc": "Run SQL"}]
        logging.info(f"   🔌 [MCP CLIENT]: Synced {len(self.synced_tools)} tools from server.")
        
    def run_agent_loop(self, user_prompt: str):
        logging.info(f"\n   👤 [USER]: {user_prompt}")
        
        # 1. Ask LLM what to do
        decision = self.llm.decide_tool(user_prompt, self.synced_tools)
        
        if decision:
            logging.info(f"   🧠 [LLM]: Decided to call '{decision['call']}'")
            # 2. Client sends RPC request to Server
            logging.info(f"   📤 [MCP CLIENT]: Sending JSON-RPC call to Server...")
            logging.info(f"   📥 [MCP CLIENT]: Received SQL results from Server.")
            logging.info(f"   🧠 [LLM]: Based on the SQL results, you have 5 new users.")
            
    def shutdown(self):
        logging.info("\n   🛑 [MCP CLIENT]: Shutting down. Killing all zombie subprocesses!")

def run_client_demo():
    print("\n" + "=" * 50)
    print("🚀 BUILDING AN MCP CLIENT")
    print("=" * 50)
    
    llm = SimulatedLLM()
    client = MCPClientAgent(llm)
    
    try:
        logging.info("▶️ [INITIALIZATION]")
        client.connect("npx @modelcontextprotocol/server-postgres")
        
        logging.info("\n▶️ [AGENT EXECUTION]")
        client.run_agent_loop("How many users signed up today?")
        
    finally:
        # Crucial for preventing zombie processes!
        client.shutdown()

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("If you are building your own AI Agent logic in Node.js or Python, you")
    print("should build it as an MCP Client. This instantly grants your Agent access")
    print("to the massive ecosystem of open-source MCP servers (Github, Notion, Jira)")
    print("without you having to write a single line of API integration code yourself.")

if __name__ == "__main__":
    print("\n=== TOPIC 13-08: MCP CLIENT ===\n")
    run_client_demo()
