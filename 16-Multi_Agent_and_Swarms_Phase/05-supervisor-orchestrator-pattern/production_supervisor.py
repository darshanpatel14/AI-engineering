import logging
import time

# --- PREREQUISITES ---
# (Simulating a Smart Supervisor Pattern routing tasks dynamically)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class Worker:
    def __init__(self, name: str, behavior: str):
        self.name = name
        self.behavior = behavior
        
    def execute(self, payload: str):
        logging.info(f"      -> ⚙️ [{self.name}]: Executing task based on '{payload}'...")
        time.sleep(0.5)
        return f"[{self.name} output]: {self.behavior} completed for {payload}"

class SmartSupervisor:
    def __init__(self):
        self.coder = Worker("CoderAgent", "Wrote Python script")
        self.researcher = Worker("ResearchAgent", "Scraped 5 articles")
        
    def orchestrate(self, user_query: str):
        logging.info(f"\n   👔 [SUPERVISOR]: Received query: '{user_query}'")
        
        # The LLM decides the routing logic based on intent
        if "build" in user_query.lower() or "code" in user_query.lower():
            logging.info("   👔 [SUPERVISOR]: Intent is coding. Routing to CoderAgent.")
            result = self.coder.execute("Specs for the app")
            
        elif "find" in user_query.lower() or "search" in user_query.lower():
            logging.info("   👔 [SUPERVISOR]: Intent is research. Routing to ResearchAgent.")
            result = self.researcher.execute("Search terms")
            
        else:
            logging.info("   👔 [SUPERVISOR]: Intent unclear. Handling directly.")
            result = "I need more specific instructions."
            
        logging.info(f"   ✅ [SUPERVISOR FINAL VERDICT]: Task is done. Returning '{result}' to User.")

def run_supervisor_demo():
    print("\n" + "=" * 50)
    print("🚀 SUPERVISOR / ORCHESTRATOR PATTERN")
    print("=" * 50)
    
    supervisor = SmartSupervisor()
    
    # Task 1
    supervisor.orchestrate("Find me the latest news on AI.")
    
    # Task 2
    supervisor.orchestrate("Build a react component for a button.")

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("The Supervisor Pattern is the backbone of production Multi-Agent systems.")
    print("It prevents Agents from wandering off-topic by placing a central node")
    print("in charge of all routing. The Supervisor delegates the work, waits for")
    print("the result, and decides if the task is finished. Always use this pattern")
    print("instead of letting 5 agents talk in an unstructured group chat.")

if __name__ == "__main__":
    print("\n=== TOPIC 16-05: SUPERVISOR PATTERN ===\n")
    run_supervisor_demo()
