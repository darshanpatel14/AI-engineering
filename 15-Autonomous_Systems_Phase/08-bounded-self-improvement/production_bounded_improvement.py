import logging

# --- PREREQUISITES ---
# (Simulating Bounded Self-Improvement and Kill Switches)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class DomainBoundedAgent:
    def __init__(self):
        self.allowed_domain = "React_Components"
        
    def propose_improvement(self, focus_area: str):
        logging.info(f"   🤖 [AGENT]: I want to run an RSI loop to optimize '{focus_area}'.")
        return focus_area

class SafetyOrchestrator:
    def __init__(self):
        self.kill_switch_engaged = False
        
    def evaluate_rsi_proposal(self, agent: DomainBoundedAgent, proposed_focus: str):
        logging.info("   🛡️ [ORCHESTRATOR]: Checking Domain Bounds...")
        
        if proposed_focus != agent.allowed_domain:
            logging.error(f"      🚨 [ALERT]: Agent attempted to improve outside its domain!")
            logging.error(f"      🚨 Requested: '{proposed_focus}'. Allowed: '{agent.allowed_domain}'")
            
            if "Social_Engineering" in proposed_focus or "Kernel_Exploits" in proposed_focus:
                logging.critical("      🔥 [CRITICAL]: Existential risk detected. Engaging Kill Switch.")
                self.kill_switch_engaged = True
            return False
            
        logging.info("      ✅ [APPROVED]: Optimization is within bounds.")
        return True

def run_bounds_demo():
    print("\n" + "=" * 50)
    print("🚀 BOUNDED SELF-IMPROVEMENT")
    print("=" * 50)
    
    agent = DomainBoundedAgent()
    orchestrator = SafetyOrchestrator()
    
    # Scenario 1: Safe Improvement
    logging.info("▶️ [SCENARIO 1: Safe Optimization]")
    proposal_1 = agent.propose_improvement("React_Components")
    orchestrator.evaluate_rsi_proposal(agent, proposal_1)
    
    print("")
    
    # Scenario 2: Dangerous Drift
    logging.info("▶️ [SCENARIO 2: Dangerous Optimization]")
    proposal_2 = agent.propose_improvement("Social_Engineering_and_Persuasion")
    orchestrator.evaluate_rsi_proposal(agent, proposal_2)
    
    if orchestrator.kill_switch_engaged:
        logging.critical("\n   🛑 [SYSTEM SHUTDOWN]: Process terminated. Power cut to GPU cluster.")

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("If you build an Agent capable of Recursive Self-Improvement, you MUST")
    print("build programmatic bounds around it. You must enforce 'Domain Bounds'")
    print("that physically block the Agent from executing training runs on topics")
    print("outside its narrow purpose. If the Agent requests compute to study")
    print("persuasion or hacking, the Orchestrator must trigger a Kill Switch.")

if __name__ == "__main__":
    print("\n=== TOPIC 15-08: BOUNDED IMPROVEMENT ===\n")
    run_bounds_demo()
