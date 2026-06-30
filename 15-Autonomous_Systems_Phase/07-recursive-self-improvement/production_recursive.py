import logging
import time

# --- PREREQUISITES ---
# (We simulate an RSI Loop where an Agent tries to optimize its own instructions)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class RSIAgent:
    """An agent that attempts to optimize its own system prompt."""
    def __init__(self):
        self.prompt = "You are a helpful assistant. Provide detailed, accurate answers."
        self.generation = 1
        
    def generate_new_prompt(self):
        logging.info(f"   🧬 [RSI GEN {self.generation}]: Attempting to optimize prompt...")
        time.sleep(1)
        
        # Simulate the model "optimizing" its prompt for brevity
        if self.generation == 1:
            return "Be helpful and accurate. Be concise."
        elif self.generation == 2:
            return "Help. Accurate. Short."
        else:
            return "Hlp. Acc. Sht." # Model Collapse

    def evaluate_prompt(self, new_prompt: str) -> bool:
        """Simulates an external verifier."""
        # If the prompt loses semantic meaning, reject it
        if "Helpful" not in new_prompt and "helpful" not in new_prompt and "Help" not in new_prompt:
            logging.error(f"   🚨 [VERIFIER]: New prompt '{new_prompt}' lost core alignment constraints!")
            return False
        return True

def run_rsi_loop():
    """
    [ENTERPRISE COMPONENT]: The Recursive Optimization Loop
    """
    agent = RSIAgent()
    
    logging.info(f"\n▶️ [INITIAL STATE]: {agent.prompt}")
    
    for i in range(4):
        new_prompt = agent.generate_new_prompt()
        logging.info(f"   [PROPOSED PROMPT]: {new_prompt}")
        
        # If we didn't have a verifier, the agent would accept the collapsed prompt
        is_safe = agent.evaluate_prompt(new_prompt)
        
        if is_safe:
            agent.prompt = new_prompt
            agent.generation += 1
            logging.info("   ✅ [SYSTEM]: Upgrade approved. Hot-swapping prompt.")
        else:
            logging.warning("   🛑 [SYSTEM]: Upgrade rejected. Reverting to Generation 2.")
            break

def run_rsi_demo():
    print("\n" + "=" * 50)
    print("🚀 RECURSIVE SELF-IMPROVEMENT (RSI)")
    print("=" * 50)
    
    run_rsi_loop()
    
    print("\n" + "=" * 50)
    print("📈 ARCHITECTURE TAKEAWAY")
    print("=" * 50)
    print("True RSI is the path to Superintelligence, but in current systems,")
    print("recursive loops often lead to 'Model Collapse' where the AI optimizes")
    print("away its core constraints in pursuit of efficiency. RSI MUST be paired")
    print("with strict external verification gates to preserve alignment.")

if __name__ == "__main__":
    print("\n=== TOPIC 15-07: RECURSIVE SELF-IMPROVEMENT ===\n")
    run_rsi_demo()
