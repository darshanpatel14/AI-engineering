import logging
import time

# --- PREREQUISITES ---
# (We simulate a Coder Agent and a Reviewer Agent loop)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class CoderAgent:
    def __init__(self):
        self.code = "def authenticate():\n    return True  # TODO: add logic"
        
    def write_code(self, feedback: str = None) -> str:
        logging.info("   🧑‍💻 [CODER AGENT]: Writing code...")
        time.sleep(1)
        
        if feedback:
            logging.info(f"   🧠 [CODER REASONING]: Applying feedback: '{feedback}'")
            self.code = "def authenticate(user, password):\n    return check_db(user, password)"
            
        return self.code

class ReviewerAgent:
    def review(self, code: str) -> dict:
        logging.info("   🧐 [REVIEWER AGENT]: Reviewing Pull Request...")
        time.sleep(1.5)
        
        if "TODO" in code or "return True" in code:
            logging.warning("   🚨 [REVIEWER]: Rejecting Code. Found hardcoded returns and TODOs.")
            return {"status": "rejected", "feedback": "You hardcoded 'return True'. You must actually check the database."}
            
        logging.info("   ✅ [REVIEWER]: Approving Code. Logic looks solid.")
        return {"status": "approved", "feedback": "Looks good to me."}

def run_pr_loop():
    """
    [ENTERPRISE COMPONENT]: The Code Review Orchestration
    """
    coder = CoderAgent()
    reviewer = ReviewerAgent()
    
    max_rounds = 3
    feedback = None
    
    for rnd in range(1, max_rounds + 1):
        logging.info(f"\n--- PR REVIEW ROUND {rnd} ---")
        
        # 1. Coder Generates
        pr_code = coder.write_code(feedback)
        logging.info(f"   [PR SUBMITTED]:\n{pr_code}\n")
        
        # 2. Reviewer Grades
        review_result = reviewer.review(pr_code)
        
        if review_result["status"] == "approved":
            logging.info("\n✅ [SYSTEM]: PR Merged to Main.")
            break
        else:
            feedback = review_result["feedback"]
            logging.info("   🔄 [SYSTEM]: Routing PR back to Coder.")

def run_reviewer_demo():
    print("\n" + "=" * 50)
    print("🚀 THE REVIEWER AGENT")
    print("=" * 50)
    
    run_pr_loop()
    
    print("\n" + "=" * 50)
    print("📈 ARCHITECTURE TAKEAWAY")
    print("=" * 50)
    print("Never let an LLM commit directly to main. Always decouple")
    print("generation from evaluation by using a dedicated Reviewer Agent")
    print("to act as an automated gatekeeper, checking for security flaws")
    print("and hardcoded hallucinations before merging.")

if __name__ == "__main__":
    print("\n=== TOPIC 14-39: REVIEWER AGENT ===\n")
    run_reviewer_demo()
