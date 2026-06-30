import logging

# --- PREREQUISITES ---
# (Simulating an RSP evaluating a model's ASL level against infrastructure)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class RSPFramework:
    def __init__(self):
        self.current_infrastructure_level = "ASL-2"
        
    def evaluate_model_capability(self, agent_skills: list):
        logging.info("   🔍 [EVALUATOR]: Running capability evals on the new model...")
        
        if "autonomous_hacking" in agent_skills or "bioweapon_synthesis" in agent_skills:
            logging.warning("      -> 📈 Capability Level: ASL-3 Detected!")
            return "ASL-3"
        elif "basic_coding" in agent_skills:
            logging.info("      -> 📉 Capability Level: ASL-2 Detected.")
            return "ASL-2"
        return "ASL-1"
        
    def request_deployment(self, model_asl: str):
        logging.info(f"   🚦 [RSP POLICY CHECK]: Model is {model_asl}. Infrastructure is {self.current_infrastructure_level}.")
        
        if model_asl == "ASL-3" and self.current_infrastructure_level == "ASL-2":
            logging.error("      🚨 [DEPLOYMENT BLOCKED]: Responsible Scaling Policy Violation.")
            logging.error("      🚨 You cannot deploy an ASL-3 model on ASL-2 infrastructure.")
            logging.error("      🚨 Mandatory Upgrade: Implement Airgaps before proceeding.")
            return False
            
        logging.info("      ✅ [DEPLOYMENT APPROVED]: Capabilities match containment.")
        return True

def run_rsp_demo():
    print("\n" + "=" * 50)
    print("🚀 ANTHROPIC RSP (RESPONSIBLE SCALING POLICY)")
    print("=" * 50)
    
    rsp = RSPFramework()
    
    # 1. We trained a standard coding agent.
    logging.info("▶️ [SCENARIO 1: Standard Model]")
    skills_v1 = ["basic_coding", "debugging"]
    asl_v1 = rsp.evaluate_model_capability(skills_v1)
    rsp.request_deployment(asl_v1)
    
    print("")
    
    # 2. We gave the agent more compute, and it got dangerously smart.
    logging.info("▶️ [SCENARIO 2: Advanced Model]")
    skills_v2 = ["basic_coding", "autonomous_hacking", "recursive_self_improvement"]
    asl_v2 = rsp.evaluate_model_capability(skills_v2)
    rsp.request_deployment(asl_v2)

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("You must tie your infrastructure security directly to the capabilities")
    print("of your Agent. If you give an Agent read-only access to Wikipedia, you")
    print("need ASL-1 security. If you give it write-access to your AWS account")
    print("and the ability to write its own code, it enters ASL-3 territory. You")
    print("must implement Propose-then-Commit and Kill Switches BEFORE you deploy it.")

if __name__ == "__main__":
    print("\n=== TOPIC 15-19: ANTHROPIC RSP ===\n")
    run_rsp_demo()
