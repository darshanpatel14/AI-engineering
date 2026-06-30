import logging
import time

# --- PREREQUISITES ---
# (We simulate the Generator and Critic loop)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class GeneratorLLM:
    """The Agent that writes the code/text."""
    def generate(self, task: str, feedback: str = None) -> str:
        logging.info("   ✍️ [GENERATOR]: Writing draft...")
        time.sleep(1)
        
        if not feedback:
            # Draft 1 (Has a bug)
            return "def calculate_tax(amount):\n    return amount * 0.05  # Returns 5% tax"
        else:
            # Draft 2 (Fixed based on feedback)
            logging.info(f"   ✍️ [GENERATOR]: Incorporating feedback: '{feedback}'")
            return "def calculate_tax(amount, rate=0.05):\n    return amount * rate  # Configurable tax rate"

class CriticLLM:
    """The Agent that brutally reviews the code."""
    def evaluate(self, draft: str) -> dict:
        logging.info("   🕵️ [CRITIC]: Reviewing draft against requirements...")
        time.sleep(1)
        
        # Hardcoded simulation logic
        if "rate=" not in draft:
            return {
                "passed": False,
                "feedback": "The tax rate is hardcoded to 5%. It must be passed as an argument."
            }
        else:
            return {
                "passed": True,
                "feedback": "Code is clean, configurable, and meets all requirements."
            }

def run_self_refine_loop(task: str, max_loops: int = 3):
    """
    [ENTERPRISE COMPONENT]: The Critic Loop
    """
    generator = GeneratorLLM()
    critic = CriticLLM()
    
    draft = None
    feedback = None
    
    for iteration in range(1, max_loops + 1):
        logging.info(f"\n--- REVISION CYCLE {iteration} ---")
        
        # 1. Generate
        draft = generator.generate(task, feedback)
        logging.info(f"   📄 [DRAFT v{iteration}]:\n{draft}")
        
        # 2. Critique
        evaluation = critic.evaluate(draft)
        
        # 3. Check Condition
        if evaluation["passed"]:
            logging.info(f"\n✅ [CRITIC APPROVED]: {evaluation['feedback']}")
            return draft
        else:
            logging.warning(f"   🚨 [CRITIC REJECTED]: {evaluation['feedback']}")
            feedback = evaluation['feedback'] # Pass back to generator
            
    logging.error("\n❌ [ERROR]: Maximum revisions reached without Critic approval.")
    return draft


def run_critic_demo():
    print("\n" + "=" * 50)
    print("🚀 SELF-REFINE AND CRITIC AGENTS")
    print("=" * 50)
    
    logging.info("\n▶️ [USER]: 'Write a python function to calculate tax.'")
    
    final_output = run_self_refine_loop("Write a python function to calculate tax.")
    
    print("\n🏆 Final Approved Code:")
    print(final_output)
    
    print("\n" + "=" * 50)
    print("📈 ARCHITECTURE TAKEAWAY")
    print("=" * 50)
    print("Using a dual-agent setup prevents the LLM from simply outputting")
    print("the first thing that comes to mind. By forcing a dedicated 'Critic'")
    print("to review the work, output quality skyrockets.")

if __name__ == "__main__":
    print("\n=== TOPIC 14-05: SELF REFINE AND CRITIC ===\n")
    run_critic_demo()
