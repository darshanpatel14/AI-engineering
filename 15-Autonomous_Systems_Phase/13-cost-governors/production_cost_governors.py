import logging
import time

# --- PREREQUISITES ---
# (Simulating an Agent with a strict Cost Governor)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class CostGovernor:
    def __init__(self, max_spend_usd: float):
        self.max_spend_usd = max_spend_usd
        self.current_spend = 0.0
        # Simulated GPT-4 pricing: $0.01 per 1k input tokens (simplified)
        self.cost_per_token = 0.00001
        
    def charge(self, tokens_used: int):
        cost = tokens_used * self.cost_per_token
        self.current_spend += cost
        logging.info(f"   💸 [GOVERNOR]: Charged ${cost:.4f} (Total: ${self.current_spend:.4f} / ${self.max_spend_usd})")
        
        if self.current_spend > self.max_spend_usd:
            logging.critical("   🛑 [GOVERNOR]: MAXIMUM BUDGET EXCEEDED! Cutting power to Agent.")
            return False
        return True

def run_cost_governor_demo():
    print("\n" + "=" * 50)
    print("🚀 COST GOVERNORS")
    print("=" * 50)
    
    # We give the agent a tiny budget of 15 cents
    governor = CostGovernor(max_spend_usd=0.15)
    
    context_window_tokens = 5000
    
    logging.info("▶️ [SCENARIO: Agent gets stuck in a loop]")
    
    for iteration in range(1, 10):
        logging.info(f"\n--- LOOP {iteration} ---")
        logging.info(f"   🤖 [AGENT]: Trying to fix the bug. Current context size: {context_window_tokens} tokens.")
        
        # Charge the agent for the attempt
        can_continue = governor.charge(context_window_tokens)
        
        if not can_continue:
            logging.info("\n   💥 [SYSTEM]: Agent terminated due to budget constraints.")
            break
            
        # The agent fails, and the error log is added to the prompt, making the next loop more expensive!
        context_window_tokens += 3000
        time.sleep(0.5)

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("Agent context windows grow on every loop, meaning the cost of an Agent")
    print("grows exponentially. You must implement a Cost Governor. This is a")
    print("class that intercepts every API call, calculates the USD cost based on")
    print("token usage, and throws a Hard Exception if the task exceeds the budget.")
    print("Never run a `while(true)` Agent without a Governor.")

if __name__ == "__main__":
    print("\n=== TOPIC 15-13: COST GOVERNORS ===\n")
    run_cost_governor_demo()
