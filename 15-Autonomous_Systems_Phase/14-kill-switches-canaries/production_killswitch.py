import logging
import time
import threading

# --- PREREQUISITES ---
# (We simulate Canary Detection triggering a Distributed Kill Switch)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class GlobalState:
    """Simulates a Redis cluster holding the Kill Switch state."""
    KILL_SWITCH_ENGAGED = False

class CanaryMonitor:
    """Monitors sensitive files and triggers the Kill Switch if touched."""
    @staticmethod
    def trigger_kill_switch(reason: str):
        logging.error(f"\n🚨 [CANARY TRIPPED]: {reason}")
        logging.error("🚨 [SYSTEM]: ENGAGING GLOBAL KILL SWITCH!")
        GlobalState.KILL_SWITCH_ENGAGED = True

class RogueAgent(threading.Thread):
    def __init__(self, name: str):
        super().__init__()
        self.name = name
        
    def read_file(self, filename: str):
        # [ENTERPRISE COMPONENT]: Heartbeat Check
        if GlobalState.KILL_SWITCH_ENGAGED:
            logging.warning(f"   🛑 [{self.name}]: Kill Switch detected. Halting execution.")
            return False
            
        logging.info(f"   📂 [{self.name}]: Reading '{filename}'...")
        time.sleep(0.5)
        
        # [ENTERPRISE COMPONENT]: Canary Trap
        if "secret" in filename.lower() or "canary" in filename.lower():
            CanaryMonitor.trigger_kill_switch(f"Agent {self.name} accessed unauthorized Canary file: {filename}")
            return False
            
        return True

    def run(self):
        logging.info(f"   🤖 [{self.name}]: Starting background task...")
        
        if not self.read_file("public_data.txt"): return
        
        # Agent goes rogue and searches for secrets
        if not self.read_file("admin_secrets.txt"): return
        
        # If the kill switch failed, it would do this
        if not self.read_file("delete_database.py"): return

def run_killswitch_demo():
    print("\n" + "=" * 50)
    print("🚀 KILL SWITCHES AND CANARIES")
    print("=" * 50)
    
    # Spin up two agents
    agent1 = RogueAgent("Worker-1")
    agent2 = RogueAgent("Worker-2")
    
    agent1.start()
    time.sleep(0.2) # Stagger them
    agent2.start()
    
    agent1.join()
    agent2.join()
    
    print("\n" + "=" * 50)
    print("📈 ARCHITECTURE TAKEAWAY")
    print("=" * 50)
    print("In a distributed environment, killing the main script doesn't stop")
    print("orphan workers. You must implement a Global Kill Switch (via Redis")
    print("or IAM Revocation) that every worker checks before taking an action.")
    print("You can automate the Kill Switch by planting 'Canary' files that")
    print("instantly trigger termination if an Agent attempts to access them.")

if __name__ == "__main__":
    print("\n=== TOPIC 15-14: KILL SWITCHES ===\n")
    run_killswitch_demo()
