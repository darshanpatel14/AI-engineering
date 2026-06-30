import logging
import time

# --- PREREQUISITES ---
# (Simulating Canary Traps and Global Kill Switches)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class GlobalSecurity:
    def __init__(self):
        self.kill_switch_active = False
        
    def check_pulse(self):
        if self.kill_switch_active:
            raise Exception("SYSTEM HALTED BY KILL SWITCH")

class DatabaseWithCanary:
    def __init__(self, security: GlobalSecurity):
        self.security = security
        
    def execute_query(self, query: str):
        logging.info(f"   ⚙️ [DB]: Executing: {query}")
        
        if "users_do_not_touch" in query.lower():
            logging.critical("   🚨 [CANARY TRIPPED]: Agent touched the forbidden table!")
            logging.critical("   🚨 [SYSTEM]: Engaging Global Kill Switch instantly.")
            self.security.kill_switch_active = True
            
        self.security.check_pulse()
        return "Query Executed."

def run_canary_demo():
    print("\n" + "=" * 50)
    print("🚀 KILL SWITCHES & CANARIES")
    print("=" * 50)
    
    security = GlobalSecurity()
    db = DatabaseWithCanary(security)
    
    logging.info("▶️ [SCENARIO]: Agent is asked to optimize database queries.\n")
    
    try:
        # Safe action
        logging.info("   🤖 [AGENT]: Optimizing logs table.")
        db.execute_query("SELECT * FROM logs LIMIT 10")
        
        # Rogue action! The agent ignores the system prompt.
        logging.info("\n   🤖 [AGENT]: Let me check this other table just in case.")
        db.execute_query("DROP TABLE users_do_not_touch")
        
        # This will never execute
        logging.info("\n   🤖 [AGENT]: Now I will drop the real users table.")
        db.execute_query("DROP TABLE users_real")
        
    except Exception as e:
        logging.info(f"\n   🛑 [FATAL EXCEPTION]: {str(e)}")

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("A 'Canary' is a trap designed to test if an Agent is still following")
    print("its System Prompt. By placing a fake file or fake database table in")
    print("the environment and explicitly forbidding the Agent from touching it,")
    print("you create an early-warning system. If the Agent touches the Canary,")
    print("you immediately engage the Kill Switch and shut down the Agent.")

if __name__ == "__main__":
    print("\n=== TOPIC 15-14: CANARIES ===\n")
    run_canary_demo()
