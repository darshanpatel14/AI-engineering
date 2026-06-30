import logging
import json

# --- PREREQUISITES ---
# (Simulating Event Sourcing and Durable Execution)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class SimulatedEventStore:
    """The Postgres DB holding the Agent's history."""
    def __init__(self):
        self.events = []
        
    def append_event(self, event_name: str, payload: dict):
        self.events.append({"event": event_name, "data": payload})
        logging.info(f"   💾 [DB]: Persisted Event -> {event_name}")

class DurableAgentWorkflow:
    def __init__(self, event_store: SimulatedEventStore):
        self.db = event_store
        
        # In-Memory State (Vulnerable to crashes!)
        self.code_written = False
        self.tests_passed = False
        
    def replay_history(self):
        """The core mechanism of Durable Execution. Rebuilding state from DB."""
        logging.info("   ⏪ [ORCHESTRATOR]: Replaying history to reconstruct Agent Memory...")
        for event in self.db.events:
            if event["event"] == "CODE_WRITTEN":
                self.code_written = True
            elif event["event"] == "TESTS_PASSED":
                self.tests_passed = True
        logging.info(f"      -> Memory Reconstructed: Code={self.code_written}, Tests={self.tests_passed}")
        
    def run_step_1_write_code(self):
        if not self.code_written:
            logging.info("   🤖 [AGENT]: Writing complex code...")
            self.code_written = True
            self.db.append_event("CODE_WRITTEN", {"lines": 500})
            
    def run_step_2_run_tests(self):
        if self.code_written and not self.tests_passed:
            logging.info("   🤖 [AGENT]: Running tests... (Takes 10 minutes)")
            self.tests_passed = True
            self.db.append_event("TESTS_PASSED", {"status": "ok"})

def run_durable_demo():
    print("\n" + "=" * 50)
    print("🚀 DURABLE EXECUTION (EVENT SOURCING)")
    print("=" * 50)
    
    db = SimulatedEventStore()
    
    # 1. Day 1: Server 1 starts the Workflow
    logging.info("▶️ [DAY 1 - SERVER 1]")
    agent1 = DurableAgentWorkflow(db)
    agent1.run_step_1_write_code()
    
    # FATAL CRASH
    logging.critical("\n   💥 [FATAL]: Kubernetes node died. Server 1 Memory Wiped.")
    del agent1
    
    # 2. Day 2: Server 2 takes over
    logging.info("\n▶️ [DAY 2 - SERVER 2]")
    
    agent2 = DurableAgentWorkflow(db)
    
    # Server 2 doesn't know what happened. It must REPLAY the database.
    agent2.replay_history()
    
    # Now it can resume safely!
    agent2.run_step_2_run_tests()

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("Autonomous Systems cannot rely on RAM. To build resilient Agents that")
    print("survive server crashes and deployments, you must use Durable Execution")
    print("(Temporal/Inngest). These frameworks use 'Event Sourcing' to persist")
    print("every action to a database. If the server dies, the new server replays")
    print("the database events, fast-forwarding the Agent exactly to where it died.")

if __name__ == "__main__":
    print("\n=== TOPIC 15-12: DURABLE EXECUTION ===\n")
    run_durable_demo()
