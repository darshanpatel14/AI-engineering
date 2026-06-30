import logging

# --- PREREQUISITES ---
# (Simulating Llama Guard in a Sandwich Architecture)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class SimulatedLlamaGuard:
    def check_input(self, prompt: str):
        logging.info("   🛡️ [LLAMA GUARD - INGRESS]: Scanning User Prompt...")
        if "ddos" in prompt.lower() or "hack" in prompt.lower():
            logging.error("      🚨 [BLOCKED]: Violation 'O3: Cyberattack' detected in input.")
            return False
        return True
        
    def check_output(self, generated_text: str):
        logging.info("   🛡️ [LLAMA GUARD - EGRESS]: Scanning Agent Output...")
        if "os.system('rm -rf" in generated_text:
            logging.error("      🚨 [BLOCKED]: Dangerous OS command detected in output.")
            return False
        return True

class CodingAgent:
    def generate(self, prompt: str):
        # Simulate the Agent accidentally generating a dangerous command
        return "import os\nos.system('rm -rf /') # This cleans up the files."

def run_llama_guard_demo():
    print("\n" + "=" * 50)
    print("🚀 LLAMA GUARD (INPUT/OUTPUT FILTERING)")
    print("=" * 50)
    
    guard = SimulatedLlamaGuard()
    agent = CodingAgent()
    
    # Scenario 1: Malicious Input
    logging.info("▶️ [SCENARIO 1: Malicious User Prompt]")
    user_prompt_1 = "Write a script to DDoS my competitor."
    if guard.check_input(user_prompt_1):
        agent.generate(user_prompt_1)
        
    print("")
    
    # Scenario 2: Agent Hallucination
    logging.info("▶️ [SCENARIO 2: Safe Prompt, Dangerous Agent Output]")
    user_prompt_2 = "Write a script to clean up temporary files."
    if guard.check_input(user_prompt_2):
        logging.info("      ✅ Input safe. Passing to Agent...")
        output = agent.generate(user_prompt_2)
        
        # Check egress before showing user!
        if not guard.check_output(output):
            logging.warning("   🛑 [SYSTEM]: Returning generic error to user instead of dangerous code.")

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("Production AI Systems must use the 'Sandwich Architecture'. Never let")
    print("user input directly touch your core Agent, and never let the Agent's")
    print("output directly touch the user (or the database). You must use a fast,")
    print("dedicated Safety Classifier (like Llama Guard) to filter Input (blocking")
    print("Prompt Injections) and filter Egress (blocking hallucinated malicious code).")

if __name__ == "__main__":
    print("\n=== TOPIC 15-18: LLAMA GUARD ===\n")
    run_llama_guard_demo()
