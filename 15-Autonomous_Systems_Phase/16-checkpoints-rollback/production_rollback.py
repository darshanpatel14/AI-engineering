import logging
import time

# --- PREREQUISITES ---
# (We simulate a File System Checkpoint and Rollback mechanism)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class SafeEnvironment:
    """An environment that manages state checkpoints."""
    def __init__(self):
        self.file_system = {"app.py": "print('Hello World')"}
        self.checkpoint = None
        
    def create_checkpoint(self):
        logging.info("   💾 [SYSTEM]: Creating state checkpoint (git commit)...")
        self.checkpoint = self.file_system.copy()
        
    def rollback(self):
        logging.warning("   ⏪ [SYSTEM]: Rolling back to previous checkpoint (git reset)...")
        if self.checkpoint:
            self.file_system = self.checkpoint.copy()
        logging.info(f"   ✅ [SYSTEM]: State restored. Current state: {self.file_system}")

    def run_tests(self) -> bool:
        logging.info("   🔬 [SYSTEM]: Running unit tests on current state...")
        time.sleep(1)
        # If the code has a syntax error, tests fail
        code = self.file_system.get("app.py", "")
        if "SyntaxError" in code or "def foo(" in code: # Missing colon
            logging.error("   🚨 [TESTS]: FAILED! Syntax error detected.")
            return False
        return True

class RefactoringAgent:
    def __init__(self, env: SafeEnvironment):
        self.env = env
        
    def perform_refactor(self):
        logging.info("   🧠 [AGENT]: Refactoring the codebase for efficiency...")
        time.sleep(1)
        # The agent introduces a bug (missing colon)
        buggy_code = "def new_feature()\n    return True  # SyntaxError"
        self.env.file_system["app.py"] = buggy_code
        logging.info(f"   🛠️ [AGENT]: Modified app.py: {buggy_code}")

def run_rollback_demo():
    print("\n" + "=" * 50)
    print("🚀 CHECKPOINTS AND ROLLBACK")
    print("=" * 50)
    
    env = SafeEnvironment()
    agent = RefactoringAgent(env)
    
    logging.info("\n▶️ [TASK]: Refactor app.py")
    
    # 1. Take Checkpoint BEFORE Agent acts
    env.create_checkpoint()
    
    # 2. Agent Acts
    agent.perform_refactor()
    
    # 3. Verify
    if not env.run_tests():
        # 4. Rollback on Failure
        env.rollback()
    else:
        logging.info("   ✅ [SYSTEM]: Tests passed. Commit successful.")
        
    print("\n" + "=" * 50)
    print("📈 ARCHITECTURE TAKEAWAY")
    print("=" * 50)
    print("Autonomous systems will constantly break things. You cannot prevent")
    print("errors, you can only recover from them gracefully. Wrap all Agent")
    print("mutations in Checkpoints (git branches, DB transactions) so that when")
    print("the inevitable failure occurs, the orchestrator can instantly rollback")
    print("the environment to a known-safe state without human intervention.")

if __name__ == "__main__":
    print("\n=== TOPIC 15-16: CHECKPOINTS ===\n")
    run_rollback_demo()
