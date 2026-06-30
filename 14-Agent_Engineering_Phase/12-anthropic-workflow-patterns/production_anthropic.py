import logging
import time

# --- PREREQUISITES ---
# (We simulate the Anthropic Workflow Patterns in raw python)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class AnthropicLLM:
    """A simulated clean, reliable LLM interface."""
    def chain(self, prompt: str) -> str:
        time.sleep(0.5)
        if "Extract text" in prompt: return "Raw invoice text: $500 for services."
        if "Format to JSON" in prompt: return '{"amount": 500, "item": "services"}'
        return ""

    def worker(self, task: str) -> str:
        time.sleep(0.5)
        return f"Worker completed: {task}"

def run_prompt_chaining_workflow():
    """Pattern 1: Linear Prompt Chaining (No Autonomy, 100% Reliable)"""
    logging.info("\n--- PATTERN 1: PROMPT CHAINING ---")
    llm = AnthropicLLM()
    
    # Step 1
    logging.info("   [STEP 1]: Extracting text from document...")
    raw_text = llm.chain("Extract text from invoice.pdf")
    
    # Step 2 (Takes output of Step 1)
    logging.info("   [STEP 2]: Formatting raw text to JSON...")
    final_json = llm.chain(f"Format to JSON: {raw_text}")
    
    logging.info(f"   ✅ [FINAL OUTPUT]: {final_json}")

def run_orchestrator_worker_workflow():
    """Pattern 2: Orchestrator-Worker (Hierarchical Delegation)"""
    logging.info("\n--- PATTERN 2: ORCHESTRATOR-WORKER ---")
    llm = AnthropicLLM()
    
    logging.info("   👑 [ORCHESTRATOR]: Analyzing large project...")
    tasks = ["Write frontend UI", "Write backend API", "Write database schema"]
    
    results = []
    # This loop could easily run asynchronously (Pattern: Parallelization)
    for task in tasks:
        logging.info(f"      👷 [WORKER]: Executing sub-task: '{task}'")
        res = llm.worker(task)
        results.append(res)
        
    logging.info("   👑 [ORCHESTRATOR]: Aggregating results...")
    logging.info(f"   ✅ [FINAL OUTPUT]: Aggregated {len(results)} worker components.")

def run_anthropic_demo():
    print("\n" + "=" * 50)
    print("🚀 ANTHROPIC WORKFLOW PATTERNS")
    print("=" * 50)
    
    run_prompt_chaining_workflow()
    run_orchestrator_worker_workflow()
    
    print("\n" + "=" * 50)
    print("📈 ARCHITECTURE TAKEAWAY")
    print("=" * 50)
    print("Don't build complex, autonomous multi-agent swarms unless absolutely")
    print("necessary. 90% of enterprise use cases can be solved with simple,")
    print("deterministic Prompt Chaining or Orchestrator loops in raw Python.")

if __name__ == "__main__":
    print("\n=== TOPIC 14-12: ANTHROPIC WORKFLOWS ===\n")
    run_anthropic_demo()
