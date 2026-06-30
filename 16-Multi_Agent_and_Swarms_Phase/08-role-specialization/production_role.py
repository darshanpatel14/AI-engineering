import logging
import time

# --- PREREQUISITES ---
# (We simulate how Role, Goal, and Backstory alter Agent behavior)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class SpecializedAgent:
    def __init__(self, role: str, goal: str, backstory: str):
        self.role = role
        self.goal = goal
        self.backstory = backstory
        
    def generate_response(self, task: str) -> str:
        logging.info(f"\n   🎭 [ROLE]: {self.role}")
        logging.info(f"   🎯 [GOAL]: {self.goal}")
        time.sleep(1)
        
        # Simulate the LLM's response based on its persona
        if "Security" in self.role:
            return "I have rewritten the auth function to use Argon2 hashing, added rate limiting, and sanitized all SQL inputs."
        elif "Intern" in self.role:
            return "I used MD5 for the password. It works on my machine!"
        else:
            return "Here is a generic python script."

def run_role_specialization_demo():
    print("\n" + "=" * 50)
    print("🚀 ROLE SPECIALIZATION (PERSONAS)")
    print("=" * 50)
    
    task = "Write a login function."
    logging.info(f"\n▶️ [TASK]: {task}")
    
    # 1. The Generic Agent
    generic = SpecializedAgent(
        role="Helpful Assistant",
        goal="Help the user.",
        backstory="You are an AI."
    )
    logging.info(f"   💬 [OUTPUT]: {generic.generate_response(task)}")
    
    # 2. The Specialized Agent
    specialist = SpecializedAgent(
        role="Principal Security Architect",
        goal="Ensure absolute zero-trust security in all code.",
        backstory="You spent 10 years at the NSA. You are deeply paranoid."
    )
    logging.info(f"   💬 [OUTPUT]: {specialist.generate_response(task)}")
    
    print("\n" + "=" * 50)
    print("📈 ARCHITECTURE TAKEAWAY")
    print("=" * 50)
    print("An LLM without a persona is an 'average' of the internet.")
    print("By giving an Agent a strict Role, Goal, and Backstory (as popularized")
    print("by CrewAI), you steer the neural network into a highly specialized")
    print("region of its latent space, instantly elevating its output from")
    print("'generic script' to 'production-grade engineering'.")

if __name__ == "__main__":
    print("\n=== TOPIC 16-08: ROLE SPECIALIZATION ===\n")
    run_role_specialization_demo()
