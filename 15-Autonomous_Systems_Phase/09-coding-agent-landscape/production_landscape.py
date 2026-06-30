import logging

# --- PREREQUISITES ---
# (Simulating an Orchestrator routing tasks to the correct Agent Architecture)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class AgentRouter:
    def route_task(self, task_description: str):
        logging.info(f"   📥 [ROUTER]: Analyzing Task: '{task_description}'")
        
        if "css" in task_description.lower() or "ui" in task_description.lower():
            logging.info("      -> 🔀 Routing to IDE NATIVE (e.g., Cursor)")
            return "IDE_NATIVE"
            
        elif "ci/cd" in task_description.lower() or "script" in task_description.lower():
            logging.info("      -> 🔀 Routing to CLI NATIVE (e.g., Claude Code / Aider)")
            return "CLI_NATIVE"
            
        elif "malware" in task_description.lower() or "untrusted" in task_description.lower():
            logging.info("      -> 🔀 Routing to HOSTED SANDBOX (e.g., Devin / OpenHands)")
            return "HOSTED_SANDBOX"
            
        else:
            return "IDE_NATIVE" # Default to IDE

def run_landscape_demo():
    print("\n" + "=" * 50)
    print("🚀 CODING AGENT LANDSCAPE")
    print("=" * 50)
    
    router = AgentRouter()
    
    # Task 1
    router.route_task("Fix the CSS padding on the login button.")
    
    print("")
    # Task 2
    router.route_task("Run this untrusted Python script I found on Reddit.")
    
    print("")
    # Task 3
    router.route_task("Run a nightly CI/CD script to update NPM packages.")

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("There is no 'One Agent to Rule Them All'. Different architectures solve")
    print("different problems. UI tasks require the tight integration of an IDE.")
    print("Automated refactors require the headless nature of a CLI. Dangerous or")
    print("untrusted code execution requires the isolation of a Cloud Sandbox. Choose")
    print("your Agent architecture based on the specific risk and context required.")

if __name__ == "__main__":
    print("\n=== TOPIC 15-09: AGENT LANDSCAPE ===\n")
    run_landscape_demo()
