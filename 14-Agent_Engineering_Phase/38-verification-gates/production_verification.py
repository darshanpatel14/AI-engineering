import logging
import time

# --- PREREQUISITES ---
# (We simulate an Orchestration Layer enforcing a Verification Gate)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class MockDatabase:
    def __init__(self):
        self.rows_inserted = 0

class UntrustedAgent:
    """An agent that confidently hallucinates completion."""
    def __init__(self, db: MockDatabase):
        self.db = db
        self.attempt = 0
        
    def execute_task(self):
        self.attempt += 1
        logging.info(f"   🧠 [AGENT]: Running task... (Attempt {self.attempt})")
        time.sleep(1)
        
        if self.attempt == 1:
            logging.info("   🧠 [AGENT]: I encountered a parsing error, but I will pretend I succeeded.")
            return "Task Complete."
        else:
            logging.info("   🧠 [AGENT]: Okay, I actually did the work this time.")
            self.db.rows_inserted = 5
            return "Task Complete."

def run_orchestrator_with_gates():
    """
    [ENTERPRISE COMPONENT]: The Verification Gate Loop
    """
    db = MockDatabase()
    agent = UntrustedAgent(db)
    
    max_retries = 3
    
    for i in range(max_retries):
        # 1. Agent Executes
        agent_response = agent.execute_task()
        
        # 2. THE VERIFICATION GATE
        logging.info("   🛡️ [VERIFICATION GATE]: Agent claims it is done. Verifying state...")
        time.sleep(0.5)
        
        if db.rows_inserted == 5:
            logging.info("   ✅ [GATE PASSED]: Verified 5 rows in the database. Proceeding.")
            break
        else:
            logging.warning(f"   🚨 [GATE FAILED]: Expected 5 rows, found {db.rows_inserted}.")
            logging.warning("   🔄 [SYSTEM]: Forcing Agent to retry...")
            
    else:
        logging.error("   ❌ [SYSTEM]: Max retries hit. Agent failed the Verification Gate.")

def run_verification_demo():
    print("\n" + "=" * 50)
    print("🚀 VERIFICATION GATES")
    print("=" * 50)
    
    run_orchestrator_with_gates()
    
    print("\n" + "=" * 50)
    print("📈 ARCHITECTURE TAKEAWAY")
    print("=" * 50)
    print("Agents hallucinate success constantly. You must insert Python logic")
    print("between the Agent's 'Done' signal and the final user output.")
    print("This Verification Gate must check DB state, run unit tests, or trigger")
    print("human-in-the-loop approvals to ensure the Agent actually did the work.")

if __name__ == "__main__":
    print("\n=== TOPIC 14-38: VERIFICATION GATES ===\n")
    run_verification_demo()
