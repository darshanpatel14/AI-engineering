import logging

# --- PREREQUISITES ---
# (We simulate catching the two most common Agent Failure Modes)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class SafeAgentRunner:
    def __init__(self):
        self.context_tokens = 0
        self.max_tokens = 4000
        self.loop_count = 0
        self.max_loops = 3
        
    def execute_tool(self, tool_name: str):
        logging.info(f"   ⚙️ [SYSTEM]: Executing '{tool_name}'...")
        
        # Simulate a tool that returns too much data
        if tool_name == "fetch_huge_database":
            simulated_tokens = 5000
            if self.context_tokens + simulated_tokens > self.max_tokens:
                logging.error("      🚨 [FAILURE MODE CAUGHT]: Context Window Saturation!")
                return "ERROR: Result too large. Try filtering your query."
                
        # Simulate a tool that just fails
        if tool_name == "broken_api":
            return "ERROR: 500 Internal Server Error"
            
        return "Success"

    def run_loop(self):
        logging.info("▶️ [STARTING AGENT LOOP]")
        while True:
            self.loop_count += 1
            logging.info(f"\n--- LOOP {self.loop_count} ---")
            
            # Catch Infinite Loop
            if self.loop_count > self.max_loops:
                logging.error("   🚨 [FAILURE MODE CAUGHT]: Infinite Loop detected! Terminating Agent.")
                break
                
            # Agent tries a bad tool
            result = self.execute_tool("broken_api")
            logging.warning(f"   🧠 [AGENT]: Tool failed. I will try again exactly the same way...")

def run_failures_demo():
    print("\n" + "=" * 50)
    print("🚀 AGENTIC FAILURE MODES")
    print("=" * 50)
    
    runner = SafeAgentRunner()
    
    # 1. Catching Context Saturation
    runner.execute_tool("fetch_huge_database")
    
    # 2. Catching Infinite Loops
    runner.run_loop()

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("Agents fail differently than normal software. You must physically hardcode")
    print("limits into your orchestration engine. If you don't track the context size")
    print("manually, the LLM provider will crash your app. If you don't hardcode a")
    print("`max_iterations` ceiling, a hallucinating agent will drain your entire")
    print("API budget in 5 minutes by calling a broken API in an infinite loop.")

if __name__ == "__main__":
    print("\n=== TOPIC 14-26: FAILURE MODES ===\n")
    run_failures_demo()
