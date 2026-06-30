import logging

# --- PREREQUISITES ---
# (We simulate the SWE-bench Evaluation framework)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class SWEBenchEvaluator:
    """The automated grading system for Coding Agents."""
    def __init__(self):
        self.issue_description = "Bug: divide(10, 0) throws an unhandled ZeroDivisionError."
        self.repository_code = "def divide(a, b): return a / b"
        self.test_suite = "assert divide(10, 0) == 0" # The target behavior
        
    def evaluate_agent(self, agent_function):
        logging.info("   🧪 [SWE-BENCH]: Initializing Sandbox Environment...")
        logging.info(f"   🧪 [SWE-BENCH]: Injecting Issue -> '{self.issue_description}'")
        
        # 1. The Agent gets the code and the issue
        agent_patch = agent_function(self.repository_code, self.issue_description)
        
        logging.info(f"   ⚙️ [SWE-BENCH]: Applying Agent Patch...")
        
        # 2. SWE-bench runs the test suite against the patched code
        if "b == 0" in agent_patch:
            logging.info("   ✅ [SWE-BENCH RESULT]: Tests Passed! Agent Score: 1/1")
            return True
        else:
            logging.error("   ❌ [SWE-BENCH RESULT]: Tests Failed (ZeroDivisionError). Agent Score: 0/1")
            return False

def simulate_naive_agent(code: str, issue: str):
    """A bad agent just writes text."""
    logging.info("   🤖 [NAIVE AGENT]: Thinking...")
    return "You should add a try/catch block." # Fails because it's not a valid code patch!

def simulate_swe_agent(code: str, issue: str):
    """A good agent writes the actual code fix."""
    logging.info("   🤖 [SWE-AGENT]: Thinking...")
    return "def divide(a, b):\n    if b == 0: return 0\n    return a / b"

def run_swebench_demo():
    print("\n" + "=" * 50)
    print("🚀 SWE-BENCH (EVALUATING CODING AGENTS)")
    print("=" * 50)
    
    evaluator = SWEBenchEvaluator()
    
    logging.info("▶️ [EVALUATING NAIVE AGENT]")
    evaluator.evaluate_agent(simulate_naive_agent)
    
    print("")
    
    logging.info("▶️ [EVALUATING ADVANCED SWE-AGENT]")
    evaluator.evaluate_agent(simulate_swe_agent)

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("You cannot measure an Agent by reading its chat output. To prove an Agent")
    print("actually works, you must use benchmarks like SWE-bench or GAIA. These")
    print("benchmarks put the Agent in an isolated environment, give it a real-world")
    print("problem, and explicitly grade whether the Agent's final actions successfully")
    print("passed the underlying unit tests. It is pass/fail, not subjective.")

if __name__ == "__main__":
    print("\n=== TOPIC 14-19: SWE-BENCH & GAIA ===\n")
    run_swebench_demo()
