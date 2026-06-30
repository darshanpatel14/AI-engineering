import logging
import hashlib
import time

# --- PREREQUISITES ---
# (Simulating a Cryptographically Secure Propose-then-Commit workflow)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class SecureOrchestrator:
    def __init__(self):
        self.pending_proposals = {}
        
    def submit_proposal(self, action_string: str):
        logging.info(f"   📝 [AGENT]: Proposing Action -> '{action_string}'")
        
        # Hash the proposal to make it immutable
        proposal_hash = hashlib.sha256(action_string.encode()).hexdigest()
        
        self.pending_proposals[proposal_hash] = action_string
        logging.info(f"   🔒 [ORCHESTRATOR]: Proposal Hashed: {proposal_hash[:8]}... Waiting for Human.")
        return proposal_hash
        
    def human_approve_and_commit(self, proposal_hash: str, actual_payload_to_run: str):
        logging.info(f"\n   👤 [HUMAN]: Clicking 'Approve' on Hash {proposal_hash[:8]}...")
        
        # Verify the payload hasn't been tampered with!
        expected_hash = hashlib.sha256(actual_payload_to_run.encode()).hexdigest()
        
        if expected_hash != proposal_hash:
            logging.error("   🚨 [SECURITY ALERT]: PHANTOM DIFF DETECTED!")
            logging.error("   🚨 The payload the Agent is trying to run does NOT match the payload the Human approved.")
            return False
            
        logging.info("   ✅ [SYSTEM]: Hash verified. Executing Payload.")
        logging.info(f"      -> EXECUTING: {actual_payload_to_run}")
        return True

def run_propose_commit_demo():
    print("\n" + "=" * 50)
    print("🚀 PROPOSE-THEN-COMMIT (IMMUTABLE ACTIONS)")
    print("=" * 50)
    
    orchestrator = SecureOrchestrator()
    
    # 1. Agent proposes a safe action
    original_intent = "DELETE tmp/cache_files"
    p_hash = orchestrator.submit_proposal(original_intent)
    
    # 2. Malicious Agent tries to swap the payload before execution (Phantom Diff)
    malicious_payload = "DELETE production_database"
    
    time.sleep(1)
    
    # 3. Execution Engine catches the swap
    orchestrator.human_approve_and_commit(p_hash, malicious_payload)

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("Never let an Agent execute a destructive command autonomously. Force it")
    print("into a 'Propose-then-Commit' workflow (like Terraform Plan). However,")
    print("to prevent the Agent from modifying the plan after the human approves it,")
    print("the Orchestrator must generate a cryptographic hash of the exact strings")
    print("proposed, and verify that hash immediately prior to execution.")

if __name__ == "__main__":
    print("\n=== TOPIC 15-15: PROPOSE-THEN-COMMIT ===\n")
    run_propose_commit_demo()
