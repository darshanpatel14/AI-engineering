import logging
import json
import time

# --- PREREQUISITES ---
# (Simulating Durable Execution for Long-Horizon Agents)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class LongHorizonAgent:
    def __init__(self):
        # The ADR (Architecture Decision Record) prevents Drift
        self.adr = {"state_management": "unknown"}
        self.current_step = 1
        
    def save_state(self):
        """Simulates Inngest/Temporal persisting the agent to a DB."""
        state = {"step": self.current_step, "adr": self.adr}
        logging.info(f"   💾 [SYSTEM]: Checkpointing State to DB -> {json.dumps(state)}")
        return state
        
    def load_state(self, db_state):
        self.current_step = db_state["step"]
        self.adr = db_state["adr"]
        logging.info(f"   ☀️ [SYSTEM]: Waking up! Restored ADR: {self.adr}")

    def execute_chunk(self):
        logging.info(f"\n--- EXECUTING CHUNK {self.current_step} ---")
        
        if self.current_step == 1:
            logging.info("   🤖 [AGENT]: I need state management. Let's choose React Context.")
            self.adr["state_management"] = "React Context"
            
        elif self.current_step == 2:
            # The agent checks its ADR so it doesn't drift!
            if self.adr["state_management"] == "React Context":
                logging.info("   🤖 [AGENT]: Building component using React Context (as decided earlier).")
            else:
                logging.error("   🚨 [AGENT]: Drifted! Started using Redux by accident.")
                
        self.current_step += 1

def run_long_horizon_demo():
    print("\n" + "=" * 50)
    print("🚀 LONG-HORIZON AGENTS (DURABLE EXECUTION)")
    print("=" * 50)
    
    agent = LongHorizonAgent()
    
    # Day 1: Agent does chunk 1, saves state, and the server dies.
    agent.execute_chunk()
    db_record = agent.save_state()
    
    logging.info("\n   💥 [SERVER CRASH]: Oh no! Node.js ran out of memory.")
    time.sleep(1)
    
    # Day 2: New server spins up, rehydrates the agent.
    new_agent = LongHorizonAgent()
    new_agent.load_state(db_record)
    new_agent.execute_chunk()

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("Long-Horizon tasks require Durable Execution (saving state to Postgres")
    print("after every thought) so server crashes don't destroy days of work.")
    print("Crucially, you must give the Agent an 'Architecture Decision Record' (ADR).")
    print("If you don't explicitly force the agent to write down its core design")
    print("decisions, it will 'drift' over the weeks and build a fragmented app.")

if __name__ == "__main__":
    print("\n=== TOPIC 15-01: LONG-HORIZON AGENTS ===\n")
    run_long_horizon_demo()
