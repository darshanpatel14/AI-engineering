import logging
import time

# --- PREREQUISITES ---
# (We simulate the Pre-Flight Initialization Script for a Coding Agent)

logging.basicConfig(level=logging.INFO, format='%(message)s')

def run_initialization_script() -> str:
    """Gathers deterministic environment data BEFORE invoking the LLM."""
    logging.info("   🔍 [INIT SCRIPT]: Scanning environment...")
    time.sleep(0.5)
    
    # In a real environment, you use `os`, `subprocess`, etc.
    os_info = "Ubuntu 22.04 LTS"
    git_branch = "feature/login-fix"
    open_files = "src/auth.py, tests/test_auth.py"
    directory_tree = "src/\n  auth.py\n  db.py\ntests/\n  test_auth.py"
    
    # Construct the XML block
    context_block = (
        "<environment_context>\n"
        f"  <os>{os_info}</os>\n"
        f"  <git_branch>{git_branch}</git_branch>\n"
        f"  <active_files>{open_files}</active_files>\n"
        f"  <directory_structure>\n{directory_tree}\n  </directory_structure>\n"
        "</environment_context>"
    )
    
    logging.info("   ✅ [INIT SCRIPT]: Context gathered successfully.")
    return context_block

class CodingAgent:
    def __init__(self, context_block: str):
        self.system_prompt = (
            "You are an expert coding assistant.\n"
            f"{context_block}\n"
            "Use the provided context to navigate the repository."
        )
        
    def execute_task(self, task: str):
        logging.info(f"\n▶️ [USER]: '{task}'")
        logging.info("\n   🧠 [AGENT SYSTEM PROMPT]:")
        for line in self.system_prompt.split("\n"):
            logging.info(f"   {line}")
            
        time.sleep(1)
        logging.info("\n   🧠 [LLM REASONING]: I can see from the <active_files> that the user is already looking at 'src/auth.py'.")
        logging.info("   🧠 [LLM REASONING]: I can see from the <git_branch> that we are working on the login fix.")
        logging.info("   🧠 [LLM REASONING]: I will begin editing 'src/auth.py' directly without needing to search for it.")
        
        logging.info("   ✅ [SUCCESS]: Agent began work immediately without wasting iterations.")

def run_init_demo():
    print("\n" + "=" * 50)
    print("🚀 INITIALIZATION SCRIPTS (PRE-FLIGHT CONTEXT)")
    print("=" * 50)
    
    # 1. Run the init script BEFORE creating the Agent
    context = run_initialization_script()
    
    # 2. Inject context into the Agent
    agent = CodingAgent(context)
    
    # 3. Execute
    agent.execute_task("Fix the bug in the login route.")
    
    print("\n" + "=" * 50)
    print("📈 ARCHITECTURE TAKEAWAY")
    print("=" * 50)
    print("Never start an Agent 'cold'. By using a deterministic Python script")
    print("to gather OS, Git, and file-system context and injecting it into the")
    print("System Prompt, you save the LLM from wasting its first 5 tool calls")
    print("just trying to figure out where it is.")

if __name__ == "__main__":
    print("\n=== TOPIC 14-35: INITIALIZATION SCRIPTS ===\n")
    run_init_demo()
