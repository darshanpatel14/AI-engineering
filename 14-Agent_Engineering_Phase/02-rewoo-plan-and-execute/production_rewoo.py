import logging
import time

# --- PREREQUISITES ---
# (We simulate the ReWoo / Plan-and-Execute architecture)

logging.basicConfig(level=logging.INFO, format='%(message)s')

def simulate_planner_llm(user_prompt: str):
    """The Brain: It does not execute tools. It only generates a DAG/Plan."""
    logging.info("   🧠 [PLANNER]: Analyzing request and generating upfront plan...")
    
    # Notice this is a Directed Acyclic Graph (DAG)
    plan = {
        "step_1": {"action": "search", "args": "Apple Inc"},
        "step_2": {"action": "search", "args": "Microsoft Corp"},
        "step_3": {"action": "summarize", "depends_on": ["step_1", "step_2"]}
    }
    
    logging.info(f"   🧠 [PLANNER]: Generated 3-step plan. Shutting down.")
    return plan

def simulate_executor_engine(plan: dict):
    """The Muscle: Pure Python code. No LLM required. Highly parallel."""
    logging.info("   ⚙️ [EXECUTOR]: Analyzing Plan...")
    
    # The executor realizes Step 1 and 2 don't depend on anything, so it runs them in parallel!
    logging.info("   ⚙️ [EXECUTOR]: Step 1 and Step 2 are independent. Running in PARALLEL...")
    
    # Simulate parallel execution (JS: Promise.all)
    time.sleep(1) 
    result_1 = "Apple is a tech company."
    result_2 = "Microsoft makes Windows."
    logging.info(f"      -> Step 1 Result: {result_1}")
    logging.info(f"      -> Step 2 Result: {result_2}")
    
    logging.info("   ⚙️ [EXECUTOR]: Proceeding to Step 3 (Depends on 1 & 2)...")
    return [result_1, result_2]

def run_rewoo_demo():
    print("\n" + "=" * 50)
    print("🚀 REWOO (PLAN-AND-EXECUTE)")
    print("=" * 50)
    
    user_prompt = "Compare Apple and Microsoft."
    logging.info(f"▶️ [USER]: '{user_prompt}'\n")
    
    # 1. Plan Phase
    plan = simulate_planner_llm(user_prompt)
    
    # 2. Execute Phase
    print("")
    raw_results = simulate_executor_engine(plan)
    
    # 3. Synthesize Phase (Final LLM Call)
    logging.info("\n   🧠 [SYNTHESIZER]: Writing final answer based on execution results...")
    logging.info(f"   ✅ [FINAL ANSWER]: Based on the data ({raw_results}), both are major tech companies.")

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("The standard Agent Loop is highly sequential and slow. By adopting the")
    print("Plan-and-Execute pattern (ReWoo), you use an expensive LLM ONCE to write")
    print("a plan, and then use pure code to execute that plan in parallel. This")
    print("saves tokens, reduces latency, and makes the system highly deterministic.")

if __name__ == "__main__":
    print("\n=== TOPIC 14-02: REWOO PLAN-AND-EXECUTE ===\n")
    run_rewoo_demo()
