import logging
import time

# --- PREREQUISITES ---
# (We simulate the Voyager 'Code as Memory' pattern)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class SkillLibrary:
    """Simulates a Vector DB storing executable Python Skills."""
    def __init__(self):
        self.skills = {}
        
    def save_skill(self, name: str, description: str, code: str):
        logging.info(f"      💾 [SKILL LIBRARY]: Saving new skill '{name}'...")
        self.skills[name] = {"description": description, "code": code}
        
    def retrieve_skill(self, task_description: str) -> str:
        # Simulate Vector Search
        for name, data in self.skills.items():
            if name in task_description.lower():
                logging.info(f"      🔍 [SKILL LIBRARY]: Retrieved '{name}' for task '{task_description}'")
                return data["code"]
        return None

class VoyagerAgent:
    def __init__(self):
        self.library = SkillLibrary()
        
    def execute_task(self, task: str):
        logging.info(f"\n▶️ [AGENT TASK]: '{task}'")
        time.sleep(1)
        
        # 1. Check if we already know how to do this
        code = self.library.retrieve_skill(task)
        
        if code:
            logging.info("   🧠 [LLM]: I already know how to do this! Executing from library...")
            self._execute_sandbox(code)
            
        else:
            logging.info("   🧠 [LLM]: I don't know how to do this. I must write a new Skill.")
            # 2. Simulate LLM writing a new skill
            time.sleep(1)
            if "hello" in task:
                new_skill_code = "print('Hello World from the newly learned skill!')"
                skill_name = "hello"
            else:
                new_skill_code = "print('I learned something new!')"
                skill_name = "unknown"
                
            logging.info(f"   📝 [LLM]: Generated new python code:\n{new_skill_code}")
            
            # 3. Test and save the skill
            self._execute_sandbox(new_skill_code)
            self.library.save_skill(skill_name, "Prints a greeting", new_skill_code)


    def _execute_sandbox(self, code: str):
        """[ENTERPRISE COMPONENT]: Always execute AI code in a sandbox."""
        logging.info("   ⚙️ [SANDBOX EXECUTION]:")
        try:
            # We use exec for simulation. In prod, use Docker or WASM.
            exec(code)
        except Exception as e:
            logging.error(f"Execution failed: {e}")

def run_voyager_demo():
    print("\n" + "=" * 50)
    print("🚀 SKILL LIBRARIES (VOYAGER PATTERN)")
    print("=" * 50)
    
    agent = VoyagerAgent()
    
    # 1. Agent encounters a novel task
    logging.info("\n--- DAY 1 ---")
    agent.execute_task("Write a script to say hello.")
    
    # 2. Agent encounters the same task later
    logging.info("\n--- DAY 2 ---")
    agent.execute_task("Run the hello script.")
    
    print("\n" + "=" * 50)
    print("📈 ARCHITECTURE TAKEAWAY")
    print("=" * 50)
    print("Instead of prompting an LLM to re-reason through a problem every time,")
    print("the Agent writes Python code once and saves it to a Vector DB.")
    print("On future iterations, it retrieves and executes the Python file. ")
    print("Code becomes a form of permanent, executable memory.")

if __name__ == "__main__":
    print("\n=== TOPIC 14-10: SKILL LIBRARIES ===\n")
    run_voyager_demo()
