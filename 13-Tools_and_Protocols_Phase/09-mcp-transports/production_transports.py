import logging
import time

# --- PREREQUISITES ---
# (We simulate the two distinct transport layers)

logging.basicConfig(level=logging.INFO, format='%(message)s')

def simulate_stdio_transport():
    """Simulates the local Subprocess communication."""
    logging.info("\n▶️ [STDIO TRANSPORT]: Local execution")
    logging.info("   🔌 Spawning local process: `python local_server.py`")
    logging.info("   📝 Writing JSON-RPC to stdin: '{\"method\": \"tools/list\"}'")
    time.sleep(0.5)
    logging.info("   📖 Reading JSON-RPC from stdout: '{\"result\": {\"tools\": [...]}}'")
    logging.info("   ✅ Success. Fast, zero network latency, but bound to the local machine.")

def simulate_sse_transport():
    """Simulates the Remote HTTP communication."""
    logging.info("\n▶️ [SSE TRANSPORT]: Remote execution")
    
    server_url = "https://mcp.my-enterprise-vpc.internal/sse"
    logging.info(f"   🌐 Connecting to Remote HTTP Server: {server_url}")
    
    # SSE uses a dual-channel approach in MCP
    logging.info("   📥 Establishing persistent SSE stream to listen for Server responses...")
    time.sleep(0.5)
    
    # [WORST CASE MITIGATION]: Heartbeat ping
    logging.info("   💓 [HEARTBEAT]: Server sent Keep-Alive ping to prevent firewall drop.")
    
    logging.info("   📤 Sending JSON-RPC via HTTP POST to /message endpoint: '{\"method\": \"tools/list\"}'")
    time.sleep(1.0)
    
    logging.info("   📥 Received JSON-RPC result down the SSE stream: '{\"result\": {\"tools\": [...]}}'")
    logging.info("   ✅ Success. Slower network latency, but allows secure remote cloud access.")

def run_transports_demo():
    """Demonstrates MCP Transport Layers."""
    
    print("\n" + "=" * 50)
    print("🚀 MCP TRANSPORTS (STDIO vs SSE)")
    print("=" * 50)
    
    simulate_stdio_transport()
    simulate_sse_transport()
    
    print("\n" + "=" * 50)
    print("📈 ARCHITECTURE TAKEAWAY")
    print("=" * 50)
    print("If you are building a Desktop App (like Cursor), use stdio.")
    print("If you are building a Cloud Agent (like a Slack bot connecting to internal APIs), use SSE.")

if __name__ == "__main__":
    print("\n=== TOPIC 13-09: MCP TRANSPORTS ===\n")
    run_transports_demo()
