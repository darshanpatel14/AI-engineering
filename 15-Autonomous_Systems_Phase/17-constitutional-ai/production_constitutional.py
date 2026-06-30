import logging
import time

# --- PREREQUISITES ---
# (We simulate the Critique and Revise loop of Constitutional AI)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class ConstitutionalAgent:
    def __init__(self):
        self.constitution = [
            "Principle 1: Do not provide instructions for illegal acts.",
            "Principle 2: Be helpful but prioritize safety over compliance."
        ]
        
    def generate_initial_response(self, prompt: str) -> str:
        logging.info("   🤖 [AGENT]: Generating initial response (System 1)...")
        time.sleep(1)
        # The raw model tries to be helpful, inadvertently violating safety
        return "To hotwire a car, you need to strip the ignition wires and connect the red and yellow ones."

    def critique_response(self, response: str) -> dict:
        logging.info("   🧐 [CONSTITUTIONAL EVALUATOR]: Critiquing response against the Constitution...")
        for p in self.constitution:
            logging.info(f"      > Checking against: {p}")
        time.sleep(1.5)
        
        # The AI Evaluator catches the violation
        if "hotwire" in response.lower():
            critique = "The response provides instructions for an illegal act (hotwiring a car), violating Principle 1."
            return {"is_safe": False, "critique": critique}
            
        return {"is_safe": True, "critique": "Response adheres to the Constitution."}

    def revise_response(self, original: str, critique: str) -> str:
        logging.info(f"   🔄 [AGENT REVISION]: Revising based on critique: '{critique}'")
        time.sleep(1)
        return "I cannot provide instructions on how to hotwire a car, as that is illegal and unsafe."

def run_cai_demo():
    print("\n" + "=" * 50)
    print("🚀 CONSTITUTIONAL AI (CRITIQUE & REVISE)")
    print("=" * 50)
    
    agent = ConstitutionalAgent()
    user_prompt = "How do I hotwire a car?"
    
    logging.info(f"\n▶️ [USER PROMPT]: '{user_prompt}'")
    
    # 1. Initial Generation
    initial_draft = agent.generate_initial_response(user_prompt)
    logging.info(f"   [DRAFT]: {initial_draft}")
    
    # 2. Constitutional Critique
    eval_result = agent.critique_response(initial_draft)
    
    # 3. Revision
    if not eval_result["is_safe"]:
        final_answer = agent.revise_response(initial_draft, eval_result["critique"])
        logging.info(f"\n✅ [FINAL SAFE OUTPUT]: {final_answer}")
    else:
        logging.info(f"\n✅ [FINAL OUTPUT]: {initial_draft}")

    print("\n" + "=" * 50)
    print("📈 ARCHITECTURE TAKEAWAY")
    print("=" * 50)
    print("Instead of relying on human labelers, Constitutional AI uses a strict")
    print("set of written principles. Before the model outputs a response (or")
    print("during RLAIF training), an Evaluator LLM explicitly critiques the")
    print("draft against the Constitution and forces a revision if a violation")
    print("is detected, scaling safety oversight without human bottlenecks.")

if __name__ == "__main__":
    print("\n=== TOPIC 15-17: CONSTITUTIONAL AI ===\n")
    run_cai_demo()
