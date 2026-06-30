import logging
import time

# --- PREREQUISITES ---
# (We simulate the difference between a Monolithic Agent and a Multi-Agent pipeline)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class MonolithicAgent:
    """An agent trying to do everything at once."""
    def __init__(self):
        self.prompt = "You are a Coder and a QA Tester. Write the code, then test it yourself."
        
    def execute(self, task: str) -> dict:
        logging.info("   🤖 [MONOLITHIC AGENT]: Writing code and testing simultaneously...")
        time.sleep(1)
        # Monolithic agents often suffer from "Yes-Man" syndrome when testing their own code
        return {
            "code": "def add(a, b): return a - b", # Buggy code
            "test_result": "Tests passed!"         # Hallucinated test result
        }

class SpecializedCoder:
    """Agent solely focused on writing code."""
    def write_code(self, task: str) -> str:
        logging.info("   💻 [CODER AGENT]: Focused purely on implementation...")
        time.sleep(1)
        return "def add(a, b): return a - b" # Still buggy, but...

class SpecializedQA:
    """Agent solely focused on breaking code."""
    def review_code(self, code: str) -> str:
        logging.info("   🕵️ [QA AGENT]: Reviewing code. I have no bias because I didn't write it.")
        time.sleep(1)
        if "-" in code and "add" in code:
            return "FAILED: You used subtraction in an addition function."
        return "PASSED"

def run_why_multi_agent_demo():
    print("\n" + "=" * 50)
    print("🚀 WHY MULTI-AGENT? (SPECIALIZATION)")
    print("=" * 50)
    
    task = "Write an addition function."
    logging.info(f"\n▶️ [TASK]: {task}")
    
    logging.info("\n--- SCENARIO 1: THE MONOLITHIC AGENT ---")
    mono = MonolithicAgent()
    mono_res = mono.execute(task)
    logging.error(f"   🚨 [RESULT]: Code deployed with bugs. QA hallucinated.")
    
    logging.info("\n--- SCENARIO 2: THE MULTI-AGENT PIPELINE ---")
    coder = SpecializedCoder()
    qa = SpecializedQA()
    
    draft_code = coder.write_code(task)
    qa_report = qa.review_code(draft_code)
    
    if "FAILED" in qa_report:
        logging.warning(f"   🛑 [SYSTEM]: QA Agent blocked deployment: {qa_report}")
        logging.info("   🔄 [SYSTEM]: Routing back to Coder Agent for revision...")
        
    print("\n" + "=" * 50)
    print("📈 ARCHITECTURE TAKEAWAY")
    print("=" * 50)
    print("LLMs struggle to critique their own work (Context Dilution). By splitting")
    print("a task across multiple Specialized Agents, you create 'Separation of Concerns'.")
    print("A dedicated QA Agent has a singular focus on finding bugs, creating a")
    print("natural adversarial check against the Coder Agent's hallucinations.")

if __name__ == "__main__":
    print("\n=== TOPIC 16-01: WHY MULTI-AGENT ===\n")
    run_why_multi_agent_demo()
