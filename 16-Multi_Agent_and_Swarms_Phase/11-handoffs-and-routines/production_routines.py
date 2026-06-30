import logging
import time

# --- PREREQUISITES ---
# (Simulating an Agent constrained by a Routine with an Escape Hatch)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class SupportAgent:
    def __init__(self):
        self.routine_step = 1
        self.failures = 0
        
    def execute_routine(self, user_input: str):
        logging.info(f"\n   👤 [USER]: '{user_input}'")
        time.sleep(0.5)
        
        # Step 1: Ask for ID
        if self.routine_step == 1:
            if "order id" in user_input.lower() or "123" in user_input:
                self.routine_step = 2
                return "🤖 [AGENT]: Thank you for the Order ID. Processing refund..."
            else:
                self.failures += 1
                
                # ESCAPE HATCH TRIGGER
                if self.failures >= 3:
                    logging.warning("   🚨 [SYSTEM]: Routine Deadlock detected (3 failures). Triggering Escape Hatch.")
                    return "🤖 [AGENT]: I'm having trouble. Transferring you to a human manager."
                    
                return "🤖 [AGENT]: I must have your Order ID to proceed."

def run_routines_demo():
    print("\n" + "=" * 50)
    print("🚀 HANDOFFS & ROUTINES (SOPs)")
    print("=" * 50)
    
    agent = SupportAgent()
    
    logging.info("▶️ [SCENARIO: User doesn't have an Order ID]")
    
    # Attempt 1
    resp1 = agent.execute_routine("My card was charged fraudulently!")
    logging.info(f"   💬 {resp1}")
    
    # Attempt 2
    resp2 = agent.execute_routine("I don't have an order ID, I didn't buy anything!")
    logging.info(f"   💬 {resp2}")
    
    # Attempt 3 (Deadlock triggered)
    resp3 = agent.execute_routine("Get me a human now!")
    logging.info(f"   💬 {resp3}")

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("When you Handoff a task to a specialized agent, you must provide it with")
    print("a strict 'Routine' (SOP). However, strict routines cause Deadlocks if the")
    print("user's input falls outside the expected parameters. You must program")
    print("an 'Escape Hatch' into the Orchestrator loop to detect repeated failures")
    print("and break the routine gracefully.")

if __name__ == "__main__":
    print("\n=== TOPIC 16-11: ROUTINES ===\n")
    run_routines_demo()
