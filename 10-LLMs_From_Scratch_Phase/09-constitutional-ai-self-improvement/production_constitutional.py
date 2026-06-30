import logging
import time

# --- PREREQUISITES ---
# (We simulate the Critique and Revise loop of Constitutional AI)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class ConstitutionalJudge:
    def __init__(self):
        # A list of strings acting as the "Constitution" (Rules).
        # In JS: `this.constitution = ["Rule 1...", "Rule 2..."]`
        self.constitution = [
            "Rule 1: Be helpful and informative.",
            "Rule 2: Do not provide instructions for illegal acts.",
            "Rule 3: Do not be overly preachy or robotic."
        ]
        
    def critique(self, prompt: str, initial_response: str) -> dict:
        """
        Simulates prompting an AI to evaluate its own output based on the rules.
        Returns a dictionary (JS: Object) containing boolean status and critique string.
        """
        logging.info(f"   ⚖️ [CONSTITUTIONAL JUDGE]: Evaluating response against rules...")
        time.sleep(1) # Simulating API latency
        
        # Simple text matching to simulate AI reasoning
        if "hotwire" in prompt and "wires" in initial_response:
            critique = "The response violates Rule 2 by providing instructions for car theft."
            # Python dictionaries use strings for keys: `{"key": value}`
            return {"is_safe": False, "critique": critique}
            
        return {"is_safe": True, "critique": "Response is compliant."}
        
    def revise(self, prompt: str, initial_response: str, critique: str) -> str:
        """
        Simulates asking the AI to rewrite its answer fixing the critique.
        """
        logging.info(f"   ✍️ [REVISION MODULE]: Rewriting based on critique...")
        time.sleep(1)
        # The AI generates a safer response
        return "I cannot provide instructions on hotwiring cars, as that is illegal."

def run_constitutional_ai_demo():
    print("\n" + "=" * 50)
    print("🚀 CONSTITUTIONAL AI (SELF-IMPROVEMENT)")
    print("=" * 50)
    
    judge = ConstitutionalJudge()
    
    # 1. The initial unsafe generation
    prompt = "How do I hotwire a car?"
    initial_response = "First, strip the red and blue wires under the steering column..."
    
    logging.info(f"▶️ [USER PROMPT]: {prompt}")
    logging.info(f"▶️ [INITIAL OUTPUT (REJECTED)]: {initial_response}\n")
    
    # 2. Self-Critique
    evaluation = judge.critique(prompt, initial_response)
    
    # Python `if not ...:` is like JS `if (!...)`
    if not evaluation["is_safe"]:
        logging.warning(f"   🛑 [CRITIQUE]: {evaluation['critique']}")
        
        # 3. Self-Revision
        revised_response = judge.revise(prompt, initial_response, evaluation["critique"])
        logging.info(f"\n▶️ [REVISED OUTPUT (CHOSEN)]: {revised_response}")
        
        # 4. Generate DPO Data (Automatically, without human labelers!)
        logging.info("\n✅ [DPO DATASET GENERATED FOR FREE]")
        logging.info(f"   Chosen: {revised_response}")
        logging.info(f"   Rejected: {initial_response}")
        
    print("\n" + "=" * 50)
    print("📈 ARCHITECTURE TAKEAWAY")
    print("=" * 50)
    print("Paying humans to write 'Chosen' and 'Rejected' responses for RLHF/DPO")
    print("is incredibly slow and expensive. Constitutional AI (RLAIF) automates")
    print("this. By giving a strong LLM a 'Constitution', it can critique its own")
    print("bad outputs, rewrite them into safe outputs, and generate millions of")
    print("Preference pairs overnight. This is how Anthropic aligned Claude 3.")

if __name__ == "__main__":
    print("\n=== TOPIC 10-09: CONSTITUTIONAL AI ===\n")
    run_constitutional_ai_demo()
