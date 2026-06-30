import logging

# --- PREREQUISITES ---
# (We simulate MCP Sampling, where the Server borrows the Client's LLM)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class SimulatedClientWithLLM:
    """The Client (e.g. Claude Desktop) has the LLM and the API Keys."""
    def handle_sampling_request(self, prompt_from_server: str):
        logging.info(f"   🧠 [CLIENT LLM]: The Server asked me to generate text for it.")
        logging.info(f"   🧠 [CLIENT LLM]: Generating text based on: '{prompt_from_server}'...")
        
        # Simulate LLM generation
        generated_code = "console.log('Hello from the borrowed LLM!');"
        return generated_code

class SimulatedMCPServer:
    """The Server is just Python code. It has no LLM of its own."""
    def __init__(self, client: SimulatedClientWithLLM):
        self.client = client
        
    def execute_refactor_tool(self):
        logging.info("   🖥️ [SERVER]: Executing 'refactor_code' tool...")
        logging.info("   🖥️ [SERVER]: I don't have an LLM. I will use 'Sampling' to borrow the Client's LLM.")
        
        # Server sends a request to the Client
        prompt = "Write a one-line JS console log."
        generated_code = self.client.handle_sampling_request(prompt)
        
        logging.info(f"   🖥️ [SERVER]: Received code from Client: {generated_code}")
        logging.info("   🖥️ [SERVER]: Writing code to disk...")
        return "Success! Code was refactored and saved."

def run_sampling_demo():
    print("\n" + "=" * 50)
    print("🚀 MCP SAMPLING (SERVER-INITIATED GENERATION)")
    print("=" * 50)
    
    # 1. Setup the connection
    client = SimulatedClientWithLLM()
    server = SimulatedMCPServer(client)
    
    # 2. User tells the Client to trigger the server tool
    logging.info("▶️ [USER]: 'Refactor my code.'")
    logging.info("▶️ [CLIENT]: Calling server tool 'refactor_code'...")
    
    # 3. Server executes, borrows the LLM, and finishes
    final_result = server.execute_refactor_tool()
    
    logging.info(f"\n   ✅ [CLIENT]: Tool finished. Result: {final_result}")

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("MCP Sampling is a paradigm shift. It allows you to build highly complex,")
    print("AI-driven MCP Servers without paying for API keys or bundling heavy LLMs.")
    print("The Server simply asks the Host Client (Claude, Cursor, etc) to generate")
    print("the text/code it needs on the fly. This distributes the AI compute costs")
    print("directly to the end-user.")

if __name__ == "__main__":
    print("\n=== TOPIC 13-11: MCP SAMPLING ===\n")
    run_sampling_demo()
