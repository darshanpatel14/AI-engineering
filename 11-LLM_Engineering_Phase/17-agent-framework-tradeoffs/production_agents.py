import logging
import random

# --- PREREQUISITES ---
# (We simulate the predictability tradeoff of different frameworks)

logging.basicConfig(level=logging.INFO, format='%(message)s')

def run_high_level_magic_agent():
    """
    Simulates a high-level framework like CrewAI or AutoGen.
    You give it a goal, and it decides everything on its own.
    """
    logging.info("\n▶️ [HIGH-LEVEL AGENT (e.g., CrewAI)]")
    logging.info("   Goal: Write a blog post.")
    
    # It is a black box. Sometimes it's brilliant, sometimes it breaks.
    success = random.choice([True, False])
    
    if success:
         logging.info("   ✅ Result: Wrote a beautiful 5-page blog post.")
    else:
         logging.error("   ❌ Result: Got stuck in a loop talking to another agent forever.")
         logging.error("      (And you have no idea why because the prompts are hidden!)")

def run_low_level_state_machine():
    """
    Simulates a strict graph framework like LangGraph or raw SDKs.
    You define every single step.
    """
    logging.info("\n▶️ [STRICT STATE MACHINE (e.g., LangGraph)]")
    logging.info("   Goal: Write a blog post.")
    
    # You define exactly what happens. It's boring, but safe.
    logging.info("   ⚙️ Step 1: LLM generates Outline.")
    logging.info("   ⚙️ Step 2: Custom Python code checks Outline length.")
    logging.info("   ⚙️ Step 3: LLM generates Draft.")
    
    logging.info("   ✅ Result: Consistently writes a 2-page blog post.")

def run_framework_demo():
    print("\n" + "=" * 50)
    print("🚀 AGENT FRAMEWORK TRADEOFFS")
    print("=" * 50)
    
    run_high_level_magic_agent()
    run_low_level_state_machine()

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("High-level frameworks are amazing for hackathons. You can build a team")
    print("of 5 AI agents in 10 lines of code. However, in enterprise production,")
    print("unpredictability is unacceptable. Production AI engineering heavily")
    print("favors raw SDKs or strict State Machines (LangGraph), where the developer")
    print("has 100% control over the exact prompts, the control flow, and the memory.")

if __name__ == "__main__":
    print("\n=== TOPIC 11-17: AGENT FRAMEWORKS ===\n")
    run_framework_demo()
