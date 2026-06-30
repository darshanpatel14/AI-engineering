import logging

# --- PREREQUISITES ---
# (We simulate securing an MCP Server with OAuth/JWTs)

logging.basicConfig(level=logging.INFO, format='%(message)s')

def simulate_jwt_validation(auth_header: str):
    """Simulates decrypting a JWT to find the true user ID."""
    if auth_header == "Bearer token_for_alice":
        return "user_123_alice"
    return None

def secure_mcp_tool_execution(auth_header: str, tool_args: dict):
    """
    An MCP Tool that fetches private data.
    Notice how it IGNORES the 'requested_user' from the LLM, and uses the JWT instead.
    """
    logging.info(f"   🖥️ [SERVER]: Incoming tool request -> {tool_args}")
    
    # 1. Cryptographic Validation
    true_user_id = simulate_jwt_validation(auth_header)
    
    if not true_user_id:
        logging.error("   ❌ [SERVER]: Auth failed. Missing or invalid Bearer token.")
        return "401 Unauthorized"
        
    # 2. Logic Check
    llm_requested_user = tool_args.get("requested_user")
    
    if true_user_id != llm_requested_user:
        logging.error(f"   🚨 [SECURITY BLOCK]: Token belongs to {true_user_id}, but LLM requested data for {llm_requested_user}!")
        return "403 Forbidden: You can only access your own data."
        
    logging.info(f"   ✅ [SERVER]: Returning private bank data for {true_user_id}.")
    return "Bank Balance: $5,000"

def run_oauth_demo():
    print("\n" + "=" * 50)
    print("🚀 MCP SECURITY (OAUTH 2.1)")
    print("=" * 50)
    
    my_token = "Bearer token_for_alice"
    
    logging.info("▶️ [SCENARIO A: HONEST REQUEST]")
    # Alice asks for her own data
    secure_mcp_tool_execution(my_token, {"requested_user": "user_123_alice"})
    
    logging.info("\n▶️ [SCENARIO B: MALICIOUS HACKER]")
    # Alice tries to trick the LLM into fetching Bob's data
    secure_mcp_tool_execution(my_token, {"requested_user": "user_999_bob"})

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("Never trust the LLM. If your tool requires a user ID, the LLM will just")
    print("output whatever the user typed in the chat box. If you are building a")
    print("Remote MCP Server, you MUST require an OAuth Bearer token in the HTTP")
    print("headers, and your backend must extract the user ID from the token, NOT")
    print("from the LLM's JSON payload.")

if __name__ == "__main__":
    print("\n=== TOPIC 13-16: MCP OAUTH ===\n")
    run_oauth_demo()
