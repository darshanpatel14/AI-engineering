import logging
import time
import threading

# --- PREREQUISITES ---
# (We simulate a Centralized Cost Governor tracking spend across parallel agents)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class CostGovernor:
    """A centralized token counter simulating an AI Gateway."""
    def __init__(self, max_budget_usd: float):
        self.max_budget = max_budget_usd
        self.current_spend = 0.0
        self.lock = threading.Lock()
        
    def authorize_llm_call(self, cost_estimate_usd: float) -> bool:
        logging.info(f"   💸 [GOVERNOR]: Authorizing ${cost_estimate_usd:.2f} request...")
        time.sleep(0.2)
        
        with self.lock:
            if self.current_spend + cost_estimate_usd > self.max_budget:
                logging.error(f"   🚨 [GOVERNOR]: BUDGET EXCEEDED! (Spend: ${self.current_spend:.2f} / Budget: ${self.max_budget:.2f})")
                return False
                
            self.current_spend += cost_estimate_usd
            logging.info(f"   ✅ [GOVERNOR]: Approved. Total Spend: ${self.current_spend:.2f}")
            return True

class WorkerAgent(threading.Thread):
    def __init__(self, name: str, governor: CostGovernor):
        super().__init__()
        self.name = name
        self.governor = governor
        
    def run(self):
        # Simulate the agent doing work in a loop
        for i in range(5):
            logging.info(f"   🤖 [{self.name}]: Attempting LLM call {i+1}...")
            
            # Simulated cost of $0.50 per call
            if not self.governor.authorize_llm_call(0.50):
                logging.warning(f"   🛑 [{self.name}]: API Request blocked by 402 Payment Required. Halting.")
                break
                
            # Simulate actual API work
            time.sleep(1)

def run_cost_demo():
    print("\n" + "=" * 50)
    print("🚀 COST GOVERNORS (BUDGET ENFORCEMENT)")
    print("=" * 50)
    
    # Set a strict budget of $2.00
    global_governor = CostGovernor(max_budget_usd=2.00)
    
    # Spin up 3 agents in parallel. They will try to spend $7.50 total.
    agents = [
        WorkerAgent("Agent Alpha", global_governor),
        WorkerAgent("Agent Beta", global_governor),
        WorkerAgent("Agent Gamma", global_governor)
    ]
    
    for a in agents: a.start()
    for a in agents: a.join()
    
    print("\n" + "=" * 50)
    print("📈 ARCHITECTURE TAKEAWAY")
    print("=" * 50)
    print("Autonomous systems can burn through thousands of dollars in minutes if")
    print("they enter an infinite loop. You cannot rely on local `max_iterations`.")
    print("You must route all API traffic through a central Cost Governor (like")
    print("Helicone or a Redis counter) that hard-blocks requests via 402 Errors")
    print("when a pre-defined financial limit is reached.")

if __name__ == "__main__":
    print("\n=== TOPIC 15-13: COST GOVERNORS ===\n")
    run_cost_demo()
