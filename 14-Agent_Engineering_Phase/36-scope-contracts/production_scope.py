import logging
import time

# --- PREREQUISITES ---
# (We simulate the generation and enforcement of a Scope Contract)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class ScopeEnforcedFileSystem:
    """A Tool wrapper that enforces the Scope Contract."""
    def __init__(self):
        self.allowed_files = []
        
    def set_contract(self, files: list):
        self.allowed_files = files
        logging.info(f"   📜 [CONTRACT SIGNED]: Agent is ONLY allowed to modify: {self.allowed_files}")
        
    def write_file(self, filename: str, content: str):
        logging.info(f"   🛠️ [TOOL EXECUTION]: Agent attempting to write to '{filename}'...")
        time.sleep(0.5)
        
        # [ENTERPRISE COMPONENT]: Hard Enforcement
        if filename not in self.allowed_files:
            logging.error(f"   🚨 [SCOPE VIOLATION]: Access Denied. '{filename}' is not in the Scope Contract.")
            return f"Error: You are not authorized to modify {filename}."
            
        logging.info(f"   ✅ [SUCCESS]: '{filename}' modified successfully.")
        return "Success"

class ScopedAgent:
    def __init__(self, fs: ScopeEnforcedFileSystem):
        self.fs = fs
        
    def generate_plan(self, task: str) -> list:
        logging.info(f"\n▶️ [AGENT TASK]: '{task}'")
        logging.info("   🧠 [LLM PLANNER]: Generating implementation plan...")
        time.sleep(1)
        
        # Simulated Plan
        planned_files = ["src/database.py", "src/models.py"]
        return planned_files
        
    def execute(self):
        logging.info("\n--- EXECUTION PHASE ---")
        
        # Action 1: Allowed
        logging.info("   🧠 [LLM]: I will update the database connection.")
        self.fs.write_file("src/database.py", "new code")
        
        # Action 2: Scope Creep!
        logging.info("   🧠 [LLM]: I noticed the CSS looks bad. I will fix the frontend.")
        res = self.fs.write_file("src/styles.css", "new css")
        
        if "Error" in res:
            logging.info("   🧠 [LLM]: Ah, I am not allowed to touch CSS. I will stick to the plan.")

def run_scope_demo():
    print("\n" + "=" * 50)
    print("🚀 SCOPE CONTRACTS (PREVENTING CREEP)")
    print("=" * 50)
    
    fs = ScopeEnforcedFileSystem()
    agent = ScopedAgent(fs)
    
    # 1. Planning Phase
    contract = agent.generate_plan("Refactor the database schema.")
    
    # 2. Human/System Approval Phase
    fs.set_contract(contract)
    
    # 3. Execution Phase
    agent.execute()
    
    print("\n" + "=" * 50)
    print("📈 ARCHITECTURE TAKEAWAY")
    print("=" * 50)
    print("Autonomous agents will inevitably try to fix 'bad code' they stumble across,")
    print("resulting in massive, unreviewable pull requests.")
    print("Force the Agent to generate a list of Target Files first (The Scope Contract),")
    print("and use Python to hard-block the Agent from modifying anything else.")

if __name__ == "__main__":
    print("\n=== TOPIC 14-36: SCOPE CONTRACTS ===\n")
    run_scope_demo()
