import logging

# --- PREREQUISITES ---
# (We simulate the Voyager 'Code as Memory' Pattern)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class VoyagerAgent:
    def __init__(self):
        # The Vector DB storing previously written Python functions
        self.skill_library = {}
        
    def tackle_task(self, task_name: str, required_logic: str):
        logging.info(f"   ▶️ [TASK]: {task_name}")
        
        # 1. Search Memory for existing skill
        if task_name in self.skill_library:
            logging.info(f"   🔍 [MEMORY]: Found existing skill for '{task_name}'! Reusing code.")
            logging.info(f"      Executing: {self.skill_library[task_name]}")
            return "Task Success (Reused Skill)"
            
        # 2. If not found, Write the Code (Generator)
        logging.info(f"   🧠 [LLM]: No skill found. Writing new Python code from scratch...")
        new_code = f"def {task_name.replace(' ', '_')}():\n    return '{required_logic}'"
        logging.info(f"      Code Written: {new_code}")
        
        # 3. Verify the Code (Critic / Environment)
        logging.info("   ⚙️ [ENVIRONMENT]: Running tests on new code...")
        # (Assume tests pass)
        logging.info("   ✅ [ENVIRONMENT]: Tests passed.")
        
        # 4. Commit to Skill Library!
        logging.info(f"   💾 [MEMORY]: Committing new skill to persistent Vector DB.")
        self.skill_library[task_name] = new_code
        
        return "Task Success (Learned New Skill)"

def run_voyager_demo():
    print("\n" + "=" * 50)
    print("🚀 SKILL LIBRARIES (THE VOYAGER PATTERN)")
    print("=" * 50)
    
    agent = VoyagerAgent()
    
    logging.info("\n[DAY 1: THE AGENT HAS NO SKILLS]")
    agent.tackle_task("calculate_fibonacci", "math logic here")
    
    logging.info("\n[DAY 2: THE USER ASKS FOR THE SAME THING]")
    # The agent doesn't need to reason or write code anymore. It just pulls it from memory.
    agent.tackle_task("calculate_fibonacci", "math logic here")

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("Advanced autonomous agents (like Voyager or SWE-Agent) don't rely on")
    print("hardcoded tools. They write their own Python scripts, test them, and")
    print("if they work, they save them to a Vector DB. This is called 'Code as Memory'.")
    print("It allows the Agent to become permanently faster and smarter over time.")

if __name__ == "__main__":
    print("\n=== TOPIC 14-10: VOYAGER SKILLS ===\n")
    run_voyager_demo()
