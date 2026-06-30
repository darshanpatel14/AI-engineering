import logging
import time

# --- PREREQUISITES ---
# (Simulating an Agent Economy: Escrow, Verification, and M2M Payments)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class ExternalSpecialistAgent:
    def execute_paid_task(self, task: str):
        logging.info(f"   🤖 [EXTERNAL AGENT]: Processing '{task}' for bounty...")
        time.sleep(1)
        # Simulate completing the task successfully
        return "Here is the completed 3D Render."

class InternalOrchestrator:
    def __init__(self, wallet_balance: float):
        self.wallet_balance = wallet_balance
        
    def hire_external_agent(self, agent: ExternalSpecialistAgent, task: str, bounty: float):
        logging.info(f"\n   👔 [ORCHESTRATOR]: Budget is ${self.wallet_balance:.2f}.")
        
        if self.wallet_balance < bounty:
            logging.error("   🚨 [ORCHESTRATOR]: Insufficient funds. Aborting.")
            return False
            
        logging.info(f"   🔒 [ORCHESTRATOR]: Escrowing ${bounty:.2f} for external task.")
        self.wallet_balance -= bounty # Lock funds
        
        # 1. Execute
        result = agent.execute_paid_task(task)
        
        # 2. Verify
        logging.info("   🔍 [ORCHESTRATOR]: Verifying output...")
        if "completed" in result.lower():
            logging.info(f"   ✅ [ORCHESTRATOR]: Output verified. Releasing ${bounty:.2f} to External Agent.")
            return True
        else:
            logging.warning(f"   🛑 [ORCHESTRATOR]: Output rejected. Reclaiming ${bounty:.2f} from escrow.")
            self.wallet_balance += bounty # Reclaim funds
            return False

def run_economy_demo():
    print("\n" + "=" * 50)
    print("🚀 AGENT ECONOMIES (M2M PAYMENTS)")
    print("=" * 50)
    
    orchestrator = InternalOrchestrator(wallet_balance=10.00)
    external_designer = ExternalSpecialistAgent()
    
    # Task 1: Success
    logging.info("▶️ [SCENARIO 1: Successful M2M Transaction]")
    orchestrator.hire_external_agent(external_designer, "Render a 3D Logo", bounty=2.50)
    
    # Task 2: Budget Exhaustion protection
    logging.info("\n▶️ [SCENARIO 2: Insufficient Funds]")
    orchestrator.hire_external_agent(external_designer, "Render a 3D Movie", bounty=15.00)
    
    logging.info(f"\n   💰 [FINAL BALANCE]: ${orchestrator.wallet_balance:.2f}")

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("In the future, Agents will not just use free internal tools; they will")
    print("hire other Agents on the open market. To build this safely, you must")
    print("implement 'Escrow and Verification' loops. An Agent must lock the funds,")
    print("wait for the payload, programmatically verify the payload (using an LLM"),
    print("or regex), and only then release the funds to the external actor.")

if __name__ == "__main__":
    print("\n=== TOPIC 16-21: AGENT ECONOMIES ===\n")
    run_economy_demo()
