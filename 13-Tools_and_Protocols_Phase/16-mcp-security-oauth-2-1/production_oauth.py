import logging
import json

# --- PREREQUISITES ---
# (We simulate Bearer Token validation in an MCP Server)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class SecureCloudMCPServer:
    """An MCP Server that enforces OAuth Bearer Tokens."""
    
    def __init__(self):
        # Simulated database of valid tokens and their roles
        self.valid_tokens = {
            "token_ceo_123": {"user": "Alice (CEO)", "role": "admin"},
            "token_intern_456": {"user": "Bob (Intern)", "role": "readonly"}
        }

    def _validate_token(self, auth_header: str) -> dict:
        """[ENTERPRISE COMPONENT]: Token Introspection"""
        if not auth_header or not auth_header.startswith("Bearer "):
            raise PermissionError("Missing or invalid Authorization header.")
            
        token = auth_header.split(" ")[1]
        user_context = self.valid_tokens.get(token)
        
        if not user_context:
            raise PermissionError("Invalid or Expired Token.")
            
        return user_context

    def tool_get_financial_data(self, auth_header: str) -> str:
        """An MCP Tool protected by OAuth roles."""
        logging.info(f"   ⚙️ [SERVER TOOL]: 'get_financial_data' requested.")
        
        try:
            # 1. Validate the token
            user_context = self._validate_token(auth_header)
            logging.info(f"   🔐 [AUTH SUCCESS]: Authenticated as {user_context['user']}")
            
            # 2. Enforce Row-Level Security / RBAC
            if user_context["role"] != "admin":
                logging.error("   🚨 [SECURITY BLOCK]: User lacks 'admin' role. Access Denied.")
                return "ERROR: 403 Forbidden. You do not have permission to view financials."
                
            logging.info("   ✅ [SERVER TOOL]: Authorization passed. Returning financials.")
            return "Q3 Revenue: $50M, Net Profit: $12M"
            
        except PermissionError as e:
            logging.error(f"   🚨 [AUTH BLOCK]: {e}")
            return "ERROR: 401 Unauthorized."

def run_oauth_demo():
    """Demonstrates MCP Server OAuth validation."""
    
    print("\n" + "=" * 50)
    print("🚀 MCP SECURITY: OAUTH 2.1 & RBAC")
    print("=" * 50)
    
    server = SecureCloudMCPServer()
    
    # -----------------------------------------------------
    # SCENARIO 1: THE INTERN (Confused Deputy Attempt)
    # -----------------------------------------------------
    logging.info("\n▶️ [CLIENT (Intern's Agent)]: Attempting to read financials...")
    intern_header = "Bearer token_intern_456"
    
    result_intern = server.tool_get_financial_data(intern_header)
    logging.info(f"   [AGENT SEES]: {result_intern}")
    
    # -----------------------------------------------------
    # SCENARIO 2: THE CEO
    # -----------------------------------------------------
    logging.info("\n▶️ [CLIENT (CEO's Agent)]: Attempting to read financials...")
    ceo_header = "Bearer token_ceo_123"
    
    result_ceo = server.tool_get_financial_data(ceo_header)
    logging.info(f"   [AGENT SEES]: {result_ceo}")

    print("\n" + "=" * 50)
    print("📈 ARCHITECTURE TAKEAWAY")
    print("=" * 50)
    print("Cloud MCP Servers MUST validate the Bearer token on EVERY tool call.")
    print("Never use a global master database connection inside the tool logic.")

if __name__ == "__main__":
    print("\n=== TOPIC 13-16: MCP OAUTH 2.1 ===\n")
    run_oauth_demo()
