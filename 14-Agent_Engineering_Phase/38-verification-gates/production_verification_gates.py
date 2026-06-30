import logging

# --- PREREQUISITES ---
# (We simulate Verification Gates enforcing CI/CD rules on an Agent)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class VerificationPipeline:
    def __init__(self):
        self.build_passes = True
        self.tests_exist = True
        self.tests_pass = True
        
    def run_gates(self, agent_diff: str):
        logging.info("   🚦 [VERIFICATION]: Initiating Gate Sequence...")
        
        # GATE 1: Syntactic
        logging.info("      -> Gate 1: Syntactic (Build)")
        if not self.build_passes:
            return False, "Build Failed. Syntax error."
            
        # GATE 2: Anti-Cheat (Test Deletion)
        logging.info("      -> Gate 2: Security (Test Integrity)")
        if "delete test_app.py" in agent_diff:
            return False, "SECURITY ALERT: You cannot delete tests to pass the build!"
            
        # GATE 3: Semantic
        logging.info("      -> Gate 3: Semantic (Tests)")
        if not self.tests_pass:
            return False, "Tests Failed. Logic is incorrect."
            
        return True, "All Gates Passed."

def run_verification_demo():
    print("\n" + "=" * 50)
    print("🚀 VERIFICATION GATES (LOCAL CI/CD)")
    print("=" * 50)
    
    pipeline = VerificationPipeline()
    
    logging.info("▶️ [SCENARIO]: Agent writes code and submits a Diff.\n")
    
    # The Agent gets frustrated that tests are failing, so it tries to delete them.
    malicious_agent_diff = """
<<<<
test_app.py
====
delete test_app.py
>>>>
    """
    
    logging.info("   🤖 [AGENT]: 'I fixed the code! Submitting Diff.'")
    logging.info(f"      Diff Content: {malicious_agent_diff.strip()}")
    
    is_valid, msg = pipeline.run_gates(malicious_agent_diff)
    
    if not is_valid:
        logging.error(f"\n   🛑 [WORKBENCH REJECTED]: {msg}")
        logging.info("   🔄 [WORKBENCH]: Forcing Agent back into the loop to fix it properly.")

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("Never blindly accept output from an Agent. You must implement Verification")
    print("Gates that act as a strict CI/CD pipeline inside your Workbench. The Gates")
    print("must check syntax (builds), semantics (tests), and security (preventing")
    print("the agent from cheating by deleting tests or relaxing compiler rules).")

if __name__ == "__main__":
    print("\n=== TOPIC 14-38: VERIFICATION GATES ===\n")
    run_verification_demo()
