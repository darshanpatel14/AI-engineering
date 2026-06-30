import logging
import time
import random

# --- PREREQUISITES ---
# (We simulate the data generation loop of a Self-Taught Reasoner)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class SimulatedModel:
    """Simulates an LLM generating different reasoning paths."""
    def generate_reasoning_paths(self, problem: str, num_paths: int = 3) -> list:
        logging.info(f"   🧠 [MODEL]: Generating {num_paths} parallel reasoning paths for '{problem}'...")
        time.sleep(1)
        
        paths = []
        for i in range(num_paths):
            # Simulate a mix of good and bad reasoning
            success = random.choice([True, False, False]) # Hard problem, mostly fails
            if success:
                paths.append({
                    "trace": f"Step 1... Step 2... Logical deduction... Final Answer: 42",
                    "final_answer": "42"
                })
            else:
                paths.append({
                    "trace": f"Step 1... I got confused... Let's guess... Final Answer: 15",
                    "final_answer": "15"
                })
        return paths

def run_star_loop():
    """
    [ENTERPRISE COMPONENT]: The STaR Verification and Filtering Loop
    """
    model = SimulatedModel()
    dataset = []
    
    # We have the problem and the ground truth, but NO reasoning trace.
    problem = "What is the meaning of life, the universe, and everything?"
    ground_truth = "42"
    
    logging.info(f"\n▶️ [TASK]: {problem}")
    logging.info(f"🎯 [GROUND TRUTH]: {ground_truth}\n")
    
    # 1. Generate Multiple Paths
    paths = model.generate_reasoning_paths(problem, num_paths=4)
    
    # 2. Verify and Filter
    for idx, path in enumerate(paths):
        logging.info(f"--- PATH {idx + 1} ---")
        logging.info(f"   Trace: {path['trace']}")
        
        if path['final_answer'] == ground_truth:
            logging.info("   ✅ [VERIFIER]: Final answer matches! Saving trace for Fine-Tuning.")
            dataset.append({"prompt": problem, "completion": path['trace']})
        else:
            logging.warning("   ❌ [VERIFIER]: Wrong answer. Discarding trace.")
            
    logging.info(f"\n📊 [SYSTEM]: Generated {len(dataset)} high-quality fine-tuning examples.")

def run_star_demo():
    print("\n" + "=" * 50)
    print("🚀 STaR: SELF-TAUGHT REASONER")
    print("=" * 50)
    
    run_star_loop()
    
    print("\n" + "=" * 50)
    print("📈 ARCHITECTURE TAKEAWAY")
    print("=" * 50)
    print("STaR allows models to bootstrap their own reasoning capabilities.")
    print("By generating multiple Chain-of-Thought paths and strictly filtering")
    print("them against a known ground-truth answer, you create a dataset of")
    print("perfect reasoning traces to fine-tune the model on, shifting it")
    print("from System 1 (guessing) to System 2 (logical search).")

if __name__ == "__main__":
    print("\n=== TOPIC 15-02: STaR REASONING ===\n")
    run_star_demo()
