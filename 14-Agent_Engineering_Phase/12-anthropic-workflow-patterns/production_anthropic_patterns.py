import logging

# --- PREREQUISITES ---
# (We define the 5 Anthropic Workflow Patterns)

logging.basicConfig(level=logging.INFO, format='%(message)s')

def pattern_1_prompt_chaining(input_data):
    """Linear sequence. Output of A is input to B."""
    logging.info("   ▶️ [PATTERN 1: PROMPT CHAINING]")
    step_1 = f"LLM A translates {input_data} to French."
    step_2 = f"LLM B summarizes {step_1} into a bullet point."
    return step_2

def pattern_2_routing(input_data):
    """Categorize and direct."""
    logging.info("\n   ▶️ [PATTERN 2: ROUTING]")
    if "bug" in input_data:
        return "LLM A: Handle Engineering Issue"
    return "LLM B: Handle General Support"

def pattern_3_parallelization(input_data):
    """Map-Reduce. Multiple LLMs work at once, then aggregate."""
    logging.info("\n   ▶️ [PATTERN 3: PARALLELIZATION]")
    llm_a = "Check spelling"
    llm_b = "Check tone"
    llm_c = "Check facts"
    return f"Aggregator LLM combines results from [{llm_a}, {llm_b}, {llm_c}]"

def pattern_4_orchestrator_worker(input_data):
    """Manager breaks down tasks for specialized workers."""
    logging.info("\n   ▶️ [PATTERN 4: ORCHESTRATOR-WORKER]")
    tasks = ["Write HTML", "Write CSS"]
    results = []
    for task in tasks:
        results.append(f"Worker LLM completes {task}")
    return f"Orchestrator reviews final combined app: {results}"

def pattern_5_evaluator_optimizer(input_data):
    """Actor-Critic looping until perfect."""
    logging.info("\n   ▶️ [PATTERN 5: EVALUATOR-OPTIMIZER]")
    score = 0
    loops = 0
    while score < 10 and loops < 3:
        loops += 1
        logging.info(f"      Loop {loops}: Generator writes code. Critic scores it.")
        score += 5 # Simulating improvement
    return "Final Output approved by Critic."

def run_anthropic_patterns_demo():
    print("\n" + "=" * 50)
    print("🚀 ANTHROPIC WORKFLOW PATTERNS")
    print("=" * 50)
    
    pattern_1_prompt_chaining("Hello")
    pattern_2_routing("I found a bug")
    pattern_3_parallelization("Here is an essay")
    pattern_4_orchestrator_worker("Build a website")
    pattern_5_evaluator_optimizer("Write a sorting algorithm")

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("Don't invent architectures. Anthropic codified the 5 proven ways to")
    print("connect LLMs together. Always prefer Chaining (fast, cheap, predictable)")
    print("over Autonomous Evaluator loops (slow, expensive, chaotic) unless the")
    print("complexity of the problem strictly demands it.")

if __name__ == "__main__":
    print("\n=== TOPIC 14-12: ANTHROPIC PATTERNS ===\n")
    run_anthropic_patterns_demo()
