import logging
import time

# --- PREREQUISITES ---
# (We simulate the Minimal Agent Workbench Loop)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class MinimalWorkbench:
    def __init__(self):
        self.code_state = "initial_working_state"
        
    def snapshot(self):
        logging.info("   📸 [WORKBENCH]: git commit -m 'Auto-snapshot before agent action'")
        self.saved_state = self.code_state
        
    def revert(self):
        logging.error("   ⏪ [WORKBENCH]: git reset --hard! Reverting to last known good state.")
        self.code_state = self.saved_state
        
    def run_tests(self, agent_code: str):
        logging.info(f"   ⚙️ [BASH]: Running 'npm run test' on new code...")
        time.sleep(1)
        if "force" in agent_code:
            logging.error("      -> FATAL ERROR: Peer dependencies corrupted.")
            return False
        logging.info("      -> SUCCESS: All tests pass.")
        return True

def run_workbench_demo():
    print("\n" + "=" * 50)
    print("🚀 MINIMAL AGENT WORKBENCH")
    print("=" * 50)
    
    workbench = MinimalWorkbench()
    
    logging.info("▶️ [SCENARIO]: Agent tries to fix a bug but breaks the build.")
    
    # 1. Protect the environment
    workbench.snapshot()
    
    # 2. Agent hallucinates a bad fix
    logging.info("\n   🤖 [AGENT]: I'll just force install the dependencies...")
    bad_code_execution = "npm install random-package --force"
    workbench.code_state = "corrupted_state"
    
    # 3. Workbench Verification
    success = workbench.run_tests(bad_code_execution)
    
    if not success:
        # 4. Bail out of the Dependency Spiral
        workbench.revert()
        logging.info(f"   ✅ [SYSTEM]: Current state restored to: '{workbench.code_state}'")

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("A Coding Agent is only as good as the Workbench it runs in. You must")
    print("provide the Agent with a sandbox to execute bash commands, but you")
    print("must also protect the sandbox from the Agent. By taking automated")
    print("Git Snapshots before every step, the Workbench can instantly revert")
    print("the codebase when the LLM inevitably spirals into dependency hell.")

if __name__ == "__main__":
    print("\n=== TOPIC 14-32: MINIMAL WORKBENCH ===\n")
    run_workbench_demo()
