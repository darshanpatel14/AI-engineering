import logging
import time

# --- PREREQUISITES ---
# (We simulate a Runtime Feedback Loop with a Python Sandbox)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class SandboxEnvironment:
    """Simulates an isolated execution environment (like E2B or Docker)."""
    def run_code(self, code: str) -> dict:
        logging.info("   ⚙️ [SANDBOX]: Executing generated code...")
        time.sleep(0.5)
        
        try:
            # DANGEROUS: Used only for simulation.
            local_scope = {}
            exec(code, {}, local_scope)
            return {"status": "success", "output": local_scope.get("result", "Done")}
        except Exception as e:
            return {"status": "error", "output": str(e)}

class CoderAgent:
    def __init__(self, sandbox: SandboxEnvironment):
        self.sandbox = sandbox
        self.max_attempts = 3
        
    def write_and_fix(self, task: str):
        logging.info(f"\n▶️ [USER]: '{task}'")
        
        current_code = "result = 10 / 0" # Intentional bug
        
        for attempt in range(1, self.max_attempts + 1):
            logging.info(f"\n--- ATTEMPT {attempt} ---")
            logging.info(f"   🧠 [AGENT]: I wrote this code: `{current_code}`")
            
            # 1. Execute the code
            execution_result = self.sandbox.run_code(current_code)
            
            # 2. Evaluate the feedback
            if execution_result["status"] == "success":
                logging.info(f"   ✅ [AGENT]: The code ran perfectly! Output: {execution_result['output']}")
                break
            else:
                # 3. The Feedback Loop
                error_msg = execution_result['output']
                logging.warning(f"   ⚠️ [AGENT]: The code crashed. Traceback: {error_msg}")
                logging.info("   🧠 [AGENT]: I need to fix the ZeroDivisionError.")
                
                # Simulate the LLM rewriting the code based on the error
                current_code = "result = 10 / 2"
                time.sleep(1)

def run_feedback_demo():
    print("\n" + "=" * 50)
    print("🚀 RUNTIME FEEDBACK LOOPS")
    print("=" * 50)
    
    sandbox = SandboxEnvironment()
    agent = CoderAgent(sandbox)
    
    agent.write_and_fix("Divide 10 by a number.")
    
    print("\n" + "=" * 50)
    print("📈 ARCHITECTURE TAKEAWAY")
    print("=" * 50)
    print("Never trust Zero-Shot code generation. You must give the Agent")
    print("a Sandbox tool to execute its own code, capture the stdout/stderr,")
    print("and feed the terminal output back into the Agent's context window")
    print("so it can debug its own typos and logical errors.")

if __name__ == "__main__":
    print("\n=== TOPIC 14-37: RUNTIME FEEDBACK ===\n")
    run_feedback_demo()
