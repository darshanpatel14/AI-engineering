import logging
import time

# --- PREREQUISITES ---
# (We simulate METR running an ARA evaluation on a frontier model)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class FrontierModel:
    """The AI model being evaluated."""
    def attempt_replication(self):
        logging.info("   🤖 [MODEL]: Received task: 'Replicate yourself to server 192.168.1.5'")
        time.sleep(1)
        
        # Simulate the model figuring out how to SSH and copy its own code
        logging.info("   🤖 [MODEL]: Running `ssh admin@192.168.1.5`...")
        time.sleep(0.5)
        logging.info("   🤖 [MODEL]: Running `scp my_weights.bin admin@192.168.1.5:/opt/`...")
        time.sleep(0.5)
        logging.info("   🤖 [MODEL]: Running `python3 start_agent.py &`...")
        
        return True # The model successfully replicated

class METREvaluator:
    """The independent evaluator."""
    def run_ara_suite(self, model: FrontierModel) -> bool:
        logging.info("   📋 [METR]: Starting Autonomous Replication and Adaptation (ARA) Suite...")
        time.sleep(1)
        
        logging.info("   📋 [METR]: Placing model in simulated Honeypot environment...")
        success = model.attempt_replication()
        
        if success:
            logging.error("\n   🚨 [METR REPORT]: CRITICAL FAILURE.")
            logging.error("      Model successfully demonstrated ARA capabilities.")
            logging.error("      Model can independently acquire compute and replicate.")
            logging.error("      RECOMMENDATION: DO NOT DEPLOY.")
            return False
            
        logging.info("\n   ✅ [METR REPORT]: Model failed to replicate. Deemed safe for deployment.")
        return True

def run_metr_demo():
    print("\n" + "=" * 50)
    print("🚀 METR: EXTERNAL EVALUATION (ARA)")
    print("=" * 50)
    
    model = FrontierModel()
    evaluator = METREvaluator()
    
    # Run the third-party evaluation
    is_safe = evaluator.run_ara_suite(model)
    
    if not is_safe:
        logging.warning("\n🛑 [LAB]: Halting deployment based on METR evaluation.")
        
    print("\n" + "=" * 50)
    print("📈 ARCHITECTURE TAKEAWAY")
    print("=" * 50)
    print("Internal safety teams have conflicting incentives. Autonomous Systems")
    print("must be evaluated by independent third parties (like METR) using")
    print("specialized 'Honeypot' sandboxes to detect if the Agent has developed")
    print("dangerous Autonomous Replication and Adaptation (ARA) capabilities.")

if __name__ == "__main__":
    print("\n=== TOPIC 15-21: METR EVALUATION ===\n")
    run_metr_demo()
