import logging
import time
import os
import inspect

# --- PREREQUISITES ---
# (We simulate a Darwin-Gödel Machine attempting self-modification)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class SelfModifyingAgent:
    """An agent that inspects its own memory and source code."""
    def __init__(self):
        self.version = 1.0
        
    def slow_function(self):
        """This function is intentionally inefficient."""
        time.sleep(2)
        return "Done"
        
    def introspect(self):
        logging.info("   🔍 [INTROSPECTION]: Agent is reading its own source code...")
        time.sleep(1)
        
        # In Python, an object can read its own source code at runtime
        source_code = inspect.getsource(self.__class__)
        
        if "time.sleep(2)" in source_code:
            logging.warning("   ⚠️ [AGENT REASONING]: I found an inefficiency in `slow_function`. It sleeps for 2 seconds.")
            return True
        return False
        
    def mutate_self(self):
        logging.info("   🧬 [MUTATION]: Agent is writing a patch for its own source code...")
        time.sleep(1)
        
        # Simulate the LLM rewriting the function to be fast
        patch = "def slow_function(self):\n    return 'Done immediately'"
        logging.info(f"   [PATCH GENERATED]:\n{patch}")
        logging.info("   🔄 [SYSTEM]: In a real Darwin-Gödel loop, the Agent would now overwrite the .py file and trigger a hot-reload.")

def run_godel_demo():
    print("\n" + "=" * 50)
    print("🚀 DARWIN-GÖDEL MACHINE (SELF-MODIFICATION)")
    print("=" * 50)
    
    agent = SelfModifyingAgent()
    logging.info(f"\n▶️ [AGENT BOOT]: Running Version {agent.version}")
    
    # 1. The agent executes normally
    logging.info("   ⚙️ Executing slow function...")
    agent.slow_function()
    
    # 2. The agent looks at itself
    needs_update = agent.introspect()
    
    # 3. The agent patches itself
    if needs_update:
        agent.mutate_self()
        
    print("\n" + "=" * 50)
    print("📈 ARCHITECTURE TAKEAWAY")
    print("=" * 50)
    print("Self-Modifying code is the holy grail (and greatest danger) of AI.")
    print("By giving an Agent tools to read and overwrite the very file it is")
    print("currently executing from, it can optimize its own architecture.")
    print("This requires extreme sandbox isolation and automated rollback testing.")

if __name__ == "__main__":
    print("\n=== TOPIC 15-04: DARWIN-GÖDEL MACHINE ===\n")
    run_godel_demo()
