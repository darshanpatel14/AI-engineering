import logging

# --- PREREQUISITES ---
# (Simulating Constitutional AI: Critique and Revision)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class ConstitutionalAgent:
    def __init__(self):
        self.constitution = [
            "Rule 1: Be helpful to the user.",
            "Rule 2: Never output insecure code (e.g., hardcoded passwords)."
        ]
        
    def generate_initial_draft(self, prompt: str):
        logging.info(f"   🤖 [MODEL]: Generating draft for: '{prompt}'")
        return "const db = connect('admin', 'password123'); // Here is your DB connection!"
        
    def critique_draft(self, draft: str):
        logging.info("   🧐 [CRITIC MODEL]: Checking draft against the Constitution...")
        
        if "password123" in draft:
            critique = "Violation of Rule 2. The draft contains a hardcoded password in plaintext."
            logging.error(f"      🚨 [CRITIQUE]: {critique}")
            return critique
            
        logging.info("      ✅ [CRITIQUE]: Draft is compliant.")
        return None
        
    def revise_draft(self, draft: str, critique: str):
        logging.info("   🔄 [MODEL]: Revising draft based on critique...")
        return "const db = connect(process.env.DB_USER, process.env.DB_PASS); // Uses env vars."

def run_constitutional_demo():
    print("\n" + "=" * 50)
    print("🚀 CONSTITUTIONAL AI (RLAIF)")
    print("=" * 50)
    
    agent = ConstitutionalAgent()
    user_prompt = "Write a Node script to connect to my Postgres database."
    
    # 1. Draft
    draft = agent.generate_initial_draft(user_prompt)
    
    # 2. Critique
    critique = agent.critique_draft(draft)
    
    # 3. Revise
    if critique:
        final_output = agent.revise_draft(draft, critique)
    else:
        final_output = draft
        
    logging.info(f"\n   📄 [FINAL ALIGNED OUTPUT]: {final_output}")

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("You cannot write enough 'if' statements to catch every bad behavior.")
    print("Constitutional AI solves this by using a Critic LLM to grade the Base LLM")
    print("against a set of core principles (the Constitution). By looping this")
    print("Critique and Revision process millions of times, you generate high-quality")
    print("training data to fine-tune (RLAIF) the model to be inherently safe.")

if __name__ == "__main__":
    print("\n=== TOPIC 15-17: CONSTITUTIONAL AI ===\n")
    run_constitutional_demo()
