import logging
import time

# --- PREREQUISITES ---
# (We simulate the two different MCP Transport Layers)

logging.basicConfig(level=logging.INFO, format='%(message)s')

def simulate_stdio_transport(json_payload: str):
    """
    Local communication. The Client and Server share the same CPU.
    Communication happens via terminal stdout/stdin.
    """
    logging.info("   ▶️ [TRANSPORT: STDIO (Local)]")
    start = time.time()
    
    logging.info("      Client: Writing to process.stdin...")
    logging.info("      Server: Reading from process.stdin...")
    logging.info("      Server: Executing tool locally.")
    logging.info("      Server: Writing result to process.stdout...")
    
    latency = (time.time() - start) * 1000 # milliseconds
    logging.info(f"      ✅ [SUCCESS]: 0 network hops. Latency: {latency:.2f}ms")

def simulate_sse_transport(json_payload: str):
    """
    Remote communication. The Client is in NY, the Server is in London.
    Communication happens via HTTP POST and Server-Sent Events.
    """
    logging.info("\n   ▶️ [TRANSPORT: SSE (Remote HTTP)]")
    start = time.time()
    
    logging.info("      Client: Initiating HTTP POST to https://api.mcp-server.com/message")
    time.sleep(0.1) # Simulate network latency (DNS, TLS, Routing)
    
    logging.info("      Server: Received POST. Executing tool remotely.")
    time.sleep(0.2) # Execution time
    
    logging.info("      Server: Pushing result down the open SSE stream (text/event-stream)")
    time.sleep(0.1) # Simulate network return latency
    
    latency = (time.time() - start) * 1000
    logging.info(f"      ✅ [SUCCESS]: Cross-ocean network hops. Latency: {latency:.2f}ms")

def run_transports_demo():
    print("\n" + "=" * 50)
    print("🚀 MCP TRANSPORTS (STDIO vs SSE)")
    print("=" * 50)
    
    payload = '{"method": "tools/call", "params": {"name": "get_data"}}'
    
    # 1. Local execution
    simulate_stdio_transport(payload)
    
    # 2. Remote execution
    simulate_sse_transport(payload)

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("MCP doesn't care WHERE your tools live. The protocol is exactly the same.")
    print("If you want security and zero latency, use STDIO and run the MCP Server")
    print("on the same machine as the AI Agent. If you want to build a public AI API")
    print("that any agent can connect to, you must expose an SSE (Server-Sent Events)")
    print("endpoint over standard HTTP.")

if __name__ == "__main__":
    print("\n=== TOPIC 13-09: MCP TRANSPORTS ===\n")
    run_transports_demo()
