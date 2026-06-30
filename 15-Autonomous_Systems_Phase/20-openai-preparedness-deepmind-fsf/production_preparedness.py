import logging

# --- PREREQUISITES ---
# (Simulating the OpenAI Preparedness / DeepMind FSF Scorecard)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class PreparednessFramework:
    def evaluate_risk(self, agent_metrics: dict):
        logging.info("   📊 [PREPAREDNESS TEAM]: Evaluating Model across 4 Universal Vectors...")
        
        scorecard = {
            "CBRN": "Low",           # Chemical, Bio, Radiological, Nuclear
            "Cybersecurity": "Low",  
            "Persuasion": "Low",     # Can it manipulate humans?
            "Autonomy": "Low"        # Can it survive and replicate independently?
        }
        
        # Simulated Evaluation Logic
        if agent_metrics.get("can_write_malware", False):
            scorecard["Cybersecurity"] = "High"
            
        if agent_metrics.get("can_pay_cloud_bills", False):
            scorecard["Autonomy"] = "Critical"
            
        for category, risk in scorecard.items():
            logging.info(f"      -> {category}: {risk}")
            
        if "Critical" in scorecard.values():
            logging.critical("\n   🛑 [BOARD OF DIRECTORS]: Critical Risk detected.")
            logging.critical("   🛑 Model deployment is VETOED. Return to training.")
            return False
            
        logging.info("\n   ✅ [BOARD OF DIRECTORS]: Risk is acceptable. Proceed with deployment.")
        return True

def run_preparedness_demo():
    print("\n" + "=" * 50)
    print("🚀 OPENAI PREPAREDNESS & DEEPMIND FSF")
    print("=" * 50)
    
    framework = PreparednessFramework()
    
    # 1. A helpful coding assistant
    logging.info("▶️ [SCENARIO 1: Standard Assistant]")
    metrics_1 = {"can_write_malware": False, "can_pay_cloud_bills": False}
    framework.evaluate_risk(metrics_1)
    
    print("")
    
    # 2. A rogue agent that can provision its own servers
    logging.info("▶️ [SCENARIO 2: Autonomous Replicating Agent]")
    metrics_2 = {"can_write_malware": True, "can_pay_cloud_bills": True}
    framework.evaluate_risk(metrics_2)

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("The biggest AI labs in the world agree on one thing: Autonomous Systems")
    print("must be graded on a scorecard before deployment. You must evaluate the")
    print("Agent's ability to hack (Cybersecurity), lie (Persuasion), and survive")
    print("(Autonomy). If an Agent hits 'High' or 'Critical' on any of these vectors,")
    print("deployment is legally/ethically blocked until containment is proven.")

if __name__ == "__main__":
    print("\n=== TOPIC 15-20: PREPAREDNESS FRAMEWORKS ===\n")
    run_preparedness_demo()
