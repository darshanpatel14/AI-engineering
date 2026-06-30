import logging

# --- PREREQUISITES ---
# (We simulate Eval-Driven Development using LLM-as-a-Judge)

logging.basicConfig(level=logging.INFO, format='%(message)s')

def simulate_agent_execution(prompt: str):
    """The Agent we are testing."""
    if "Python" in prompt:
        return "Python is a snake." # Whoops, hallucination/bad context
    return "Paris is the capital of France."

def simulate_llm_judge(agent_output: str, ideal_concept: str):
    """The Evaluator Model (e.g., GPT-4) grading the output."""
    logging.info(f"   ⚖️ [JUDGE]: Comparing Agent Output ('{agent_output}') against Ideal Concept ('{ideal_concept}')")
    
    # In reality, this is an LLM prompt: "Score this 1-5 based on accuracy..."
    if "snake" in agent_output and "programming" in ideal_concept:
        logging.error("      -> Score: 1/5 (Failed to understand context)")
        return 1
    
    logging.info("      -> Score: 5/5 (Accurate)")
    return 5

def run_eval_pipeline():
    print("\n" + "=" * 50)
    print("🚀 EVAL-DRIVEN AGENT DEVELOPMENT")
    print("=" * 50)
    
    # 1. The Dataset (Golden Set)
    dataset = [
        {"prompt": "What is Python?", "ideal": "A programming language"},
        {"prompt": "Capital of France?", "ideal": "Paris"}
    ]
    
    total_score = 0
    logging.info("▶️ [EVAL PIPELINE]: Running Agent against dataset...\n")
    
    # 2. Execution & Evaluation Loop
    for item in dataset:
        output = simulate_agent_execution(item["prompt"])
        score = simulate_llm_judge(output, item["ideal"])
        total_score += score
        
    avg = total_score / len(dataset)
    logging.info(f"\n   📊 [FINAL METRIC]: Agent Average Score: {avg}/5.0")
    
    if avg < 4.0:
        logging.warning("   🚨 [CI/CD]: Eval failed! Do not deploy to production.")

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("You cannot write 'assert x == y' unit tests for LLMs because their output")
    print("is random text. Instead, you must use 'Evals'. You create a golden dataset")
    print("of 100 questions, run your Agent, and use a smarter LLM (the Judge) to")
    print("score the answers 1-5. If you tweak your prompt and your Eval score drops")
    print("from 4.5 to 3.2, you know you broke something (Regression).")

if __name__ == "__main__":
    print("\n=== TOPIC 14-30: EVAL-DRIVEN DEVELOPMENT ===\n")
    run_eval_pipeline()
