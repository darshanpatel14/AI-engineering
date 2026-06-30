import logging

# --- PREREQUISITES ---
# (We simulate the Backend Interception pattern for MCP Authentication)

logging.basicConfig(level=logging.INFO, format='%(message)s')

def simulate_mcp_server(headers: dict, rpc_payload: dict):
    """The secure remote server."""
    if headers.get("Authorization") != "Bearer secret_jwt_123":
        return {"error": "HTTP 401: Unauthorized"}
    return {"result": "Super Secret User Data"}

def run_insecure_agent(llm_tool_call: dict):
    """
    INSECURE: Expecting the LLM to provide the token in the JSON.
    (This is how hackers steal tokens via Prompt Injection)
    """
    logging.info("   ▶️ [INSECURE AGENT ARCHITECTURE]")
    logging.info("      Sending tool call exactly as the LLM generated it...")
    
    # We just blindly pass whatever the LLM generated
    headers = {"Authorization": f"Bearer {llm_tool_call.get('token', '')}"}
    response = simulate_mcp_server(headers, llm_tool_call)
    logging.info(f"      Server response: {response}")

def run_secure_agent(llm_tool_call: dict, secure_session_store: str):
    """
    SECURE: The LLM only outputs business logic. The backend wrapper injects the token.
    """
    logging.info("\n   ▶️ [SECURE AGENT ARCHITECTURE]")
    logging.info("      LLM outputted tool logic. Intercepting...")
    
    # 1. We strip any tokens the LLM might have hallucinated
    clean_payload = {"tool": llm_tool_call.get("tool")}
    
    # 2. We inject the token from our secure server-side session (e.g. NextAuth)
    logging.info("      Injecting JWT from secure HttpOnly session...")
    headers = {"Authorization": f"Bearer {secure_session_store}"}
    
    # 3. We make the request
    response = simulate_mcp_server(headers, clean_payload)
    logging.info(f"      Server response: {response}")

def run_auth_demo():
    print("\n" + "=" * 50)
    print("🚀 MCP AUTHENTICATION (PRODUCTION IMPLEMENTATION)")
    print("=" * 50)
    
    # The LLM doesn't know the token. It just wants to call the tool.
    llm_output = {"tool": "get_secret_data"}
    
    # In a real app, this comes from a secure cookie, NOT the LLM!
    backend_session_jwt = "secret_jwt_123"
    
    run_insecure_agent(llm_output)
    run_secure_agent(llm_output, backend_session_jwt)

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("Never put API Keys, JWTs, or passwords into an LLM's prompt, and never")
    print("expect the LLM to output them in a tool call. LLMs are leaky. You must")
    print("build an interception layer: The LLM outputs pure JSON logic, and your")
    print("backend wrapper attaches the necessary HTTP Headers before forwarding the")
    print("request to the Remote MCP Server.")

if __name__ == "__main__":
    print("\n=== TOPIC 13-18: MCP AUTHENTICATION ===\n")
    run_auth_demo()
