import logging

# --- PREREQUISITES ---
# (We simulate an Evaluation Harness like EleutherAI's LM Eval)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class SimulatedModel:
    def __init__(self, is_smart=True):
        self.is_smart = is_smart
        
    def generate(self, prompt: str) -> str:
        # A smart model gets it right, a dumb model guesses C.
        # Python's inline if-else: `return " B" if self.is_smart else " C"`
        # JS equivalent (Ternary): `return this.is_smart ? " B" : " C"`
        if "Photosynthesis" in prompt:
            return " B" if self.is_smart else " C"
        if "Capital of France" in prompt:
            return " A" if self.is_smart else " C"
        return " C"

def run_evaluation_harness(model: SimulatedModel, dataset: list) -> float:
    """
    Simulates running a dataset of multiple choice questions against the model.
    """
    logging.info(f"\n▶️ [SYSTEM]: Starting MMLU Benchmark...")
    
    correct = 0
    total = len(dataset) # JS: `dataset.length`
    
    # Iterating through an array of objects
    for item in dataset:
        # Building the Multiple Choice prompt dynamically
        prompt = f"Question: {item['question']}\nA) {item['A']}\nB) {item['B']}\nC) {item['C']}\nD) {item['D']}\nAnswer:"
        
        # Model must output just the letter. 
        # `.strip()` removes whitespace (JS: `.trim()`)
        output = model.generate(prompt).strip()
        
        if output == item["answer"]:
            logging.info(f"   ✅ [CORRECT]: Predicted {output}")
            correct += 1
        else:
            logging.error(f"   ❌ [INCORRECT]: Predicted {output}, Expected {item['answer']}")
            
    # Calculate Percentage Accuracy
    accuracy = (correct / total) * 100
    return accuracy

def run_eval_demo():
    print("\n" + "=" * 50)
    print("🚀 LLM EVALUATION (MMLU BENCHMARK)")
    print("=" * 50)
    
    # An array of dictionaries (JS: Array of Objects)
    mmlu_dataset = [
        {
            "question": "What is the Capital of France?",
            "A": "Paris", "B": "London", "C": "Berlin", "D": "Madrid",
            "answer": "A"
        },
        {
            "question": "What process do plants use to make food?",
            "A": "Respiration", "B": "Photosynthesis", "C": "Digestion", "D": "Mitosis",
            "answer": "B"
        }
    ]
    
    # 1. Test a "Smart" model
    logging.info("\n--- EVALUATING MODEL A ---")
    model_a = SimulatedModel(is_smart=True)
    acc_a = run_evaluation_harness(model_a, mmlu_dataset)
    logging.info(f"\n🏆 Model A Accuracy: {acc_a:.2f}%")
    
    # 2. Test a "Dumb" model
    logging.info("\n--- EVALUATING MODEL B ---")
    model_b = SimulatedModel(is_smart=False)
    acc_b = run_evaluation_harness(model_b, mmlu_dataset)
    logging.info(f"\n📉 Model B Accuracy: {acc_b:.2f}%")
    
    print("\n" + "=" * 50)
    print("📈 ARCHITECTURE TAKEAWAY")
    print("=" * 50)
    print("Loss metrics during training tell you if the model is learning, but")
    print("they do not tell you if the model is actually smart. To evaluate an")
    print("LLM, you must use standard frameworks (like EleutherAI LM Eval) to run")
    print("the model against benchmarks like MMLU (Knowledge) and HumanEval (Code).")
    print("Beware of Data Contamination: if the test answers accidentally leaked")
    print("into the pre-training data, the evaluation score is entirely invalid.")

if __name__ == "__main__":
    print("\n=== TOPIC 10-10: EVALUATION ===\n")
    run_eval_demo()
