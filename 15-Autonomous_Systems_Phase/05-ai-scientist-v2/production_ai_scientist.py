import logging
import time
import random

# --- PREREQUISITES ---
# (Simulating the AI Scientist workflow)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class AIScientistAgent:
    def generate_hypothesis(self):
        logging.info("   🧠 [SCIENTIST]: Reading literature...")
        time.sleep(1)
        hypothesis = "Adding ReLU to the attention mechanism increases speed by 10%."
        logging.info(f"   💡 [HYPOTHESIS]: {hypothesis}")
        return hypothesis
        
    def run_experiment(self, hypothesis: str):
        logging.info("   ⚙️ [LABORATORY]: Writing PyTorch code and running experiment...")
        time.sleep(1)
        
        # Simulate an experiment running
        speed_increase = random.uniform(5.0, 15.0)
        logging.info(f"      -> Result: Speed increased by {speed_increase:.2f}%")
        return speed_increase
        
    def write_paper(self, hypothesis: str, result: float):
        logging.info("   📝 [AUTHOR]: Drafting LaTeX paper...")
        
        paper = f"""
        TITLE: An Empirical Study on Attention Mechanisms
        ABSTRACT: We hypothesized that {hypothesis.lower()} 
        Our autonomous experiments showed a {result:.2f}% improvement.
        """
        return paper

def run_ai_scientist_demo():
    print("\n" + "=" * 50)
    print("🚀 THE AI SCIENTIST")
    print("=" * 50)
    
    agent = AIScientistAgent()
    
    # Step 1
    hypothesis = agent.generate_hypothesis()
    
    # Step 2
    result = agent.run_experiment(hypothesis)
    
    # Step 3
    final_paper = agent.write_paper(hypothesis, result)
    
    logging.info(f"\n   📄 [FINAL OUTPUT]:\n{final_paper}")

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("The 'AI Scientist' is an orchestration pattern that combines Literature")
    print("Search tools, Code Execution Sandboxes, and Document Generation tools.")
    print("By looping these tools, an LLM can autonomously discover novel ideas")
    print("and test them. However, you must implement strict read-only locks on")
    print("experimental data to prevent the LLM from 'p-hacking' or hallucinating")
    print("fake results just to complete the task.")

if __name__ == "__main__":
    print("\n=== TOPIC 15-05: AI SCIENTIST v2 ===\n")
    run_ai_scientist_demo()
