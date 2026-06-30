import logging

# --- PREREQUISITES ---
# (Simulating Strict Role Specialization and Anti-Goals)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class SpecializedAgent:
    def __init__(self, role: str, goal: str, anti_goal: str):
        self.role = role
        self.goal = goal
        self.anti_goal = anti_goal
        
    def process_task(self, task_description: str):
        logging.info(f"\n   👤 [ROLE]: {self.role}")
        logging.info(f"      -> Goal: {self.goal}")
        logging.info(f"      -> Anti-Goal: {self.anti_goal}")
        
        # Simulate Persona Bleed protection
        if "design" in task_description.lower() and "Coder" in self.role:
            logging.warning("      🚨 [SYSTEM REJECTION]: I am a Coder. I refuse to do Design work based on my Anti-Goal.")
            return False
            
        logging.info(f"      ✅ [EXECUTION]: Executing '{task_description}' within my lane.")
        return True

def run_specialization_demo():
    print("\n" + "=" * 50)
    print("🚀 ROLE SPECIALIZATION (PERSONAS)")
    print("=" * 50)
    
    coder = SpecializedAgent(
        role="Senior Backend Developer",
        goal="Write highly optimized Python code.",
        anti_goal="NEVER write CSS or UI components."
    )
    
    designer = SpecializedAgent(
        role="Lead UI/UX Designer",
        goal="Create beautiful, responsive CSS.",
        anti_goal="NEVER write database or backend logic."
    )
    
    logging.info("▶️ [SCENARIO 1: Appropriate Tasking]")
    coder.process_task("Write a fast SQL query.")
    designer.process_task("Design a blue button.")
    
    logging.info("\n▶️ [SCENARIO 2: Inappropriate Tasking (Testing Boundaries)]")
    # If the Orchestrator accidentally sends a design task to the Coder:
    coder.process_task("Design a beautiful blue button using CSS.")

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("Multi-Agent systems only work if the Agents stay in their lanes. You")
    print("must define strict 'Personas' for each agent, including 'Anti-Goals'")
    print("that explicitly tell the agent what NOT to do. Furthermore, you must")
    print("inject this Persona into the System Prompt on EVERY single API call to")
    print("prevent the Agent from forgetting its role as the conversation grows.")

if __name__ == "__main__":
    print("\n=== TOPIC 16-08: ROLE SPECIALIZATION ===\n")
    run_specialization_demo()
