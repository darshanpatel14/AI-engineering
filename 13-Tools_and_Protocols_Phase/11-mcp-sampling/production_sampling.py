import logging
import json
import time

# --- PREREQUISITES ---
# (We simulate the Server asking the Client to run an LLM prompt)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class MockMCPClientWithSampling:
    """A Client that allows the Server to 'Sample' its LLM."""
    
    def handle_sampling_request(self, messages: list) -> str:
        logging.info(f"   [CLIENT (Sampling)]: Received request from Server to query LLM.")
        logging.info(f"   [CLIENT (Sampling)]: Prompting LLM: '{messages[0]['content']}'")
        time.sleep(1)
        
        # Simulate LLM Response
        mock_llm_response = "The data indicates a 15% growth in Q3."
        logging.info(f"   [CLIENT (Sampling)]: LLM Generated: '{mock_llm_response}'")
        return mock_llm_response

class ComplexDataServer:
    """An MCP Server that needs LLM help during a tool execution."""
    
    def __init__(self, client: MockMCPClientWithSampling):
        self.client = client # The server holds a callback to the client for Sampling
        
    def execute_data_analysis_tool(self, raw_data: str):
        logging.info(f"   ⚙️ [SERVER]: Executing complex 'data_analysis' tool...")
        logging.info(f"   ⚙️ [SERVER]: Processing raw data: {raw_data}")
        
        # The Server hits a roadblock. It needs an LLM to summarize the data.
        # It uses the MCP "Sampling" protocol to ask the Client.
        logging.info(f"\n   ⚙️ [SERVER]: Pausing execution. Initiating Sampling request to Client...")
        
        sampling_messages = [{"role": "user", "content": f"Summarize this data: {raw_data}"}]
        
        # The callback
        summary = self.client.handle_sampling_request(sampling_messages)
        
        logging.info(f"\n   ⚙️ [SERVER]: Received LLM summary from Client. Resuming execution...")
        logging.info(f"   ⚙️ [SERVER]: Finalizing report...")
        return f"FINAL REPORT: {summary} (Generated securely via Client's API key)."

def run_sampling_demo():
    """Demonstrates MCP Sampling."""
    
    print("\n" + "=" * 50)
    print("🚀 MCP SAMPLING (THE INVERSE REQUEST)")
    print("=" * 50)
    
    client = MockMCPClientWithSampling()
    server = ComplexDataServer(client)
    
    logging.info("\n▶️ [AGENT]: Calls the Server's Tool")
    
    # 1. The Agent calls a tool on the server
    final_result = server.execute_data_analysis_tool("Q1: 100, Q2: 110, Q3: 126")
    
    logging.info(f"\n✅ [AGENT]: Tool Execution Complete: {final_result}")
    
    print("\n" + "=" * 50)
    print("📈 ARCHITECTURE TAKEAWAY")
    print("=" * 50)
    print("The Server didn't need its own OpenAI API Key.")
    print("By using 'Sampling', it seamlessly borrowed the Client's LLM connection")
    print("to solve a sub-task mid-execution!")

if __name__ == "__main__":
    print("\n=== TOPIC 13-11: MCP SAMPLING ===\n")
    run_sampling_demo()
