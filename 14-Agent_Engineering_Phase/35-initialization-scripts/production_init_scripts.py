import logging
import time

# --- PREREQUISITES ---
# (We simulate warming up an Agent's environment)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class WorkbenchOrchestrator:
    def __init__(self):
        self.env_ready = False
        
    def run_init_scripts(self):
        """Hardcoded, deterministic setup. (Zero LLM tokens used)."""
        logging.info("   ⚙️ [WORKBENCH]: Running Init Scripts (Boot Sequence)...")
        
        scripts = [
            "git clone repository",
            "npm install --frozen-lockfile",
            "cp .env.example .env",
            "docker compose up mock-database -d"
        ]
        
        for script in scripts:
            logging.info(f"      -> Executing: {script}")
            time.sleep(0.5)
            
        self.env_ready = True
        logging.info("   ✅ [WORKBENCH]: Environment is WARM. Ready for Agent.")

    def invoke_agent(self):
        """The probabilistic LLM is finally called."""
        if not self.env_ready:
            logging.error("   🚨 [CRASH]: Agent tried to run 'npm test' but 'node_modules' is missing!")
            return False
            
        logging.info("   🤖 [AGENT]: Environment is perfect. Running tests...")
        logging.info("   🤖 [AGENT]: Found the bug. Fixing code...")
        return True

def run_init_demo():
    print("\n" + "=" * 50)
    print("🚀 INITIALIZATION SCRIPTS (THE BOOT SEQUENCE)")
    print("=" * 50)
    
    orchestrator = WorkbenchOrchestrator()
    
    # 1. Prepare the Sandbox
    orchestrator.run_init_scripts()
    
    # 2. Let the Agent loose
    orchestrator.invoke_agent()

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("Do not drop an AI Agent into an empty folder and expect it to figure")
    print("everything out. That wastes tokens and time. Build strict 'Init Scripts'")
    print("that clone code, install dependencies, and seed mock databases before")
    print("the LLM is even turned on. Treat the Agent like a new hire: set up")
    print("their laptop for them so they can just focus on writing code.")

if __name__ == "__main__":
    print("\n=== TOPIC 14-35: INIT SCRIPTS ===\n")
    run_init_demo()
