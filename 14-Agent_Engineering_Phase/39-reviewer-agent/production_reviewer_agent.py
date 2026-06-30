import logging
import time

# --- PREREQUISITES ---
# (We simulate a Reviewer Agent blocking a Pull Request)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class SimulatedCoderAgent:
    def __init__(self):
        self.code_version = 1
        
    def generate_diff(self):
        logging.info(f"   👨‍💻 [CODER]: Submitting V{self.code_version} of the feature.")
        if self.code_version == 1:
            return "function getUsers() { return db.query('SELECT * FROM users'); }"
        else:
            return "function getUsers() { return db.query('SELECT * FROM users LIMIT 100'); }"

class SimulatedReviewerAgent:
    def review_pr(self, diff: str):
        logging.info("   🧐 [REVIEWER]: Analyzing Pull Request...")
        time.sleep(1)
        
        # The Reviewer looks for logic flaws, not just syntax
        if "LIMIT" not in diff:
            logging.error("      -> ❌ [PR REJECTED]: 'This query is unpaginated. It will crash the server on a large DB.'")
            return False
            
        logging.info("      -> ✅ [PR APPROVED]: 'Looks good. Ready to merge.'")
        return True

def run_reviewer_demo():
    print("\n" + "=" * 50)
    print("🚀 THE REVIEWER AGENT (AUTOMATED PRs)")
    print("=" * 50)
    
    coder = SimulatedCoderAgent()
    reviewer = SimulatedReviewerAgent()
    
    # Attempt 1
    diff_1 = coder.generate_diff()
    is_approved = reviewer.review_pr(diff_1)
    
    if not is_approved:
        logging.info("\n   🔄 [WORKBENCH]: PR rejected. Sending feedback back to Coder.")
        coder.code_version = 2
        
        # Attempt 2
        print("")
        diff_2 = coder.generate_diff()
        is_approved = reviewer.review_pr(diff_2)
        
        if is_approved:
            logging.info("\n   🎉 [WORKBENCH]: PR Merged to Main!")

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("Passing unit tests is not enough. You must implement a Two-Tier system.")
    print("The 'Reviewer Agent' is a completely separate LLM call. It is prompted")
    print("to act like a grumpy Senior Engineer. It cannot write code, it can only")
    print("approve or reject the Coder's Diff. This catches logical flaws (like N+1")
    print("queries) that standard compilers miss, acting as the final safety net.")

if __name__ == "__main__":
    print("\n=== TOPIC 14-39: REVIEWER AGENT ===\n")
    run_reviewer_demo()
