import logging
import json

# --- PREREQUISITES ---
# (Simulating the Self-Taught Reasoner [STaR] Data Generation Loop)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class STaRLoop:
    def __init__(self):
        self.fine_tuning_dataset = []
        
    def simulate_llm_reasoning(self, problem: str):
        """Simulate an LLM trying to solve a problem with Chain of Thought."""
        if problem == "12 * 12":
            # Correct logic
            return "10 * 12 = 120. 2 * 12 = 24. 120 + 24 = 144.", 144
        elif problem == "15 * 15":
            # Flawed logic
            return "10 * 15 = 150. 5 * 15 = 60. 150 + 60 = 210.", 210
            
    def rationalization_step(self, problem: str, correct_answer: int):
        """If the LLM failed, we give it the answer and tell it to work backwards."""
        logging.info("   🧠 [STaR]: Working backwards from the hint...")
        return "10 * 15 = 150. 5 * 15 = 75. 150 + 75 = 225."

    def execute_star(self, problems_and_answers: list):
        for item in problems_and_answers:
            problem = item["q"]
            true_ans = item["a"]
            
            logging.info(f"\n   ❓ [PROBLEM]: {problem}")
            
            # 1. Generate
            reasoning, llm_ans = self.simulate_llm_reasoning(problem)
            logging.info(f"   🤖 [LLM THOUGHT]: {reasoning}")
            
            # 2. Filter (Rejection Sampling)
            if llm_ans == true_ans:
                logging.info("      ✅ Correct! Saving to dataset.")
                self.fine_tuning_dataset.append({"prompt": problem, "completion": reasoning})
            else:
                logging.warning(f"      ❌ Incorrect. LLM said {llm_ans}, Truth is {true_ans}.")
                
                # 3. Rationalize
                new_reasoning = self.rationalization_step(problem, true_ans)
                logging.info(f"      💡 Rationalized Thought: {new_reasoning}")
                self.fine_tuning_dataset.append({"prompt": problem, "completion": new_reasoning})

def run_star_demo():
    print("\n" + "=" * 50)
    print("🚀 STaR (SELF-TAUGHT REASONER)")
    print("=" * 50)
    
    questions = [
        {"q": "12 * 12", "a": 144},
        {"q": "15 * 15", "a": 225}
    ]
    
    loop = STaRLoop()
    loop.execute_star(questions)
    
    logging.info(f"\n   💾 [SYSTEM]: Dataset prepared for Fine-Tuning: {len(loop.fine_tuning_dataset)} items.")

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("You don't need humans to write training data to make an LLM smarter.")
    print("Using Rejection Sampling (STaR), you can have an LLM solve math problems,")
    print("automatically verify the answers in Python/JS, and save the successful")
    print("Reasoning Traces. You then Fine-Tune the model on its own successful")
    print("thoughts. This is how OpenAI o1 (Strawberry) bootstraps its intelligence.")

if __name__ == "__main__":
    print("\n=== TOPIC 15-02: STaR REASONING ===\n")
    run_star_demo()
