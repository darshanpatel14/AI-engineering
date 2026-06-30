import logging
import time

# --- PREREQUISITES ---
# (We simulate the M2M OAuth flow and JWT Verification)

logging.basicConfig(level=logging.INFO, format='%(message)s')

# ==========================================
# ENTERPRISE COMPONENT 1: THE AUTH0 SERVER
# ==========================================
def mock_auth0_token_endpoint(client_id: str, client_secret: str) -> str:
    """Simulates trading M2M credentials for a short-lived JWT."""
    logging.info(f"   🔐 [AUTH0]: Verifying Client ID '{client_id}'...")
    if client_secret == "super_secure_vault_secret":
        # Returns a simulated JWT
        return "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.simulated_payload.signature_xyz"
    raise PermissionError("Invalid Client Secret!")

# ==========================================
# ENTERPRISE COMPONENT 2: THE MCP SERVER
# ==========================================
class SecureMCPServer:
    def verify_jwt(self, token: str) -> bool:
        """Simulates cryptographically verifying the JWT signature."""
        logging.info("   🛡️ [MCP SERVER]: Mathematically verifying JWT signature...")
        time.sleep(0.5)
        if "simulated_payload" in token:
            logging.info("   ✅ [MCP SERVER]: Signature Valid. Scope: ['read:reports']")
            return True
        return False

    def handle_tool_call(self, tool_name: str, auth_token: str):
        if not self.verify_jwt(auth_token):
            return "ERROR: 401 Unauthorized"
        return f"Executing {tool_name}... Data: [Report 1, Report 2]"

# ==========================================
# ENTERPRISE COMPONENT 3: THE HEADLESS AGENT
# ==========================================
def run_headless_agent_job():
    """Simulates a 3:00 AM Cron Job Agent."""
    logging.info("\n▶️ [AGENT]: Cron job started at 03:00 AM.")
    
    # 1. Fetch secret from AWS Vault (Simulated)
    logging.info("   [AGENT]: Fetching Client Secret from AWS Secrets Manager...")
    my_secret = "super_secure_vault_secret"
    
    # 2. Get M2M Token from Auth0
    logging.info("   [AGENT]: Requesting M2M Token from Auth0...")
    jwt = mock_auth0_token_endpoint("bot_client_99", my_secret)
    
    # 3. Call the MCP Server
    logging.info("\n▶️ [AGENT]: Connecting to remote MCP Server via SSE...")
    server = SecureMCPServer()
    result = server.handle_tool_call("generate_nightly_report", jwt)
    
    logging.info(f"\n   ✅ [AGENT RESULT]: {result}")


def run_auth_demo():
    """Demonstrates M2M Authentication for Headless Agents."""
    
    print("\n" + "=" * 50)
    print("🚀 MCP AUTH IN PRODUCTION (M2M / JWT)")
    print("=" * 50)
    
    run_headless_agent_job()
    
    print("\n" + "=" * 50)
    print("📈 ARCHITECTURE TAKEAWAY")
    print("=" * 50)
    print("Headless Agents cannot rely on browser-based OAuth flows.")
    print("They must use Client Credentials (M2M) to get a JWT.")
    print("MCP Servers verify these JWTs instantly without database lookups.")

if __name__ == "__main__":
    print("\n=== TOPIC 13-18: MCP AUTH PRODUCTION ===\n")
    run_auth_demo()
