import logging
import os

# --- PREREQUISITES ---
# (We simulate MCP Roots and Path Traversal Security)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class SimulatedClient:
    def get_active_roots(self):
        """Tells the Server where the user's workspace is."""
        return [{"uri": "file:///Users/dev/my_project", "name": "Current Project"}]

class SimulatedServer:
    def __init__(self, client: SimulatedClient):
        # 1. Server asks client for Roots on startup
        logging.info("   🖥️ [SERVER]: Fetching active Roots from Client...")
        self.roots = client.get_active_roots()
        self.active_root = self.roots[0]["uri"].replace("file://", "")
        logging.info(f"   🖥️ [SERVER]: Sandboxing operations to: {self.active_root}")
        
    def execute_read_file_tool(self, requested_path: str):
        logging.info(f"\n   🖥️ [SERVER]: Tool 'read_file' called with path '{requested_path}'")
        
        # Security Check: Path Traversal Prevention
        # We simulate resolving the path (e.g., removing '../')
        resolved_path = os.path.normpath(os.path.join(self.active_root, requested_path))
        
        # JS Analogy: `if (!resolvedPath.startsWith(activeRoot)) throw Error()`
        if not resolved_path.startswith(self.active_root):
            logging.error(f"      ❌ SECURITY BLOCK: Path '{resolved_path}' escaped the Root boundary!")
            return "Error: Permission Denied."
            
        logging.info(f"      ✅ Reading file safely within boundary: {resolved_path}")
        return "File contents..."

def run_roots_demo():
    print("\n" + "=" * 50)
    print("🚀 MCP ROOTS (WORKSPACE BOUNDARIES)")
    print("=" * 50)
    
    client = SimulatedClient()
    server = SimulatedServer(client)
    
    logging.info("\n▶️ [SCENARIO A: SAFE FILE READ]")
    # The LLM wants to read a file inside the project
    server.execute_read_file_tool("src/index.js")
    
    logging.info("\n▶️ [SCENARIO B: MALICIOUS FILE READ (Path Traversal)]")
    # A malicious prompt tricks the LLM into reading passwords outside the project
    server.execute_read_file_tool("../../../etc/passwd")

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("MCP Servers run locally with high privileges. They must know the 'Root'")
    print("(the active workspace directory) to provide relevant context to the AI.")
    print("More importantly, as the backend engineer writing the MCP Server, you")
    print("MUST use that Root to cryptographically sandbox file operations, or you")
    print("will expose your users to devastating Path Traversal attacks.")

if __name__ == "__main__":
    print("\n=== TOPIC 13-12: MCP ROOTS ===\n")
    run_roots_demo()
