import logging

# --- PREREQUISITES ---
# (Simulating a Browser Agent using the 'Set of Marks' technique)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class BrowserOrchestrator:
    def parse_dom_to_marks(self):
        """
        Simulates parsing a webpage and assigning an ID to every button.
        In reality, this uses Playwright to inject bounding boxes on the screen.
        """
        logging.info("   📸 [ORCHESTRATOR]: Taking screenshot and generating 'Set of Marks'...")
        
        # The Agent doesn't see raw HTML. It sees this parsed mapping:
        som_mapping = {
            "1": "Button: 'Accept Cookies'",
            "2": "Input Field: 'Username'",
            "3": "Button: 'Login'"
        }
        
        for k, v in som_mapping.items():
            logging.info(f"      -> ID [{k}]: {v}")
            
        return som_mapping

class BrowserAgent:
    def decide_action(self, goal: str, som_mapping: dict):
        logging.info(f"\n   🤖 [AGENT]: My goal is '{goal}'. Looking at the Marks...")
        
        # The Agent must clear the cookie popup first!
        if "1" in som_mapping and "Cookies" in som_mapping["1"]:
            logging.info("   🤖 [AGENT]: I see a cookie banner blocking the screen.")
            return "click", "1"
            
        # Then it can login
        if "3" in som_mapping:
            logging.info("   🤖 [AGENT]: The screen is clear. I will click Login.")
            return "click", "3"

def run_browser_demo():
    print("\n" + "=" * 50)
    print("🚀 BROWSER AGENTS (GUI AUTOMATION)")
    print("=" * 50)
    
    orchestrator = BrowserOrchestrator()
    agent = BrowserAgent()
    
    # 1. Provide visual context to the Agent
    marks = orchestrator.parse_dom_to_marks()
    
    # 2. Agent interacts with the GUI
    action, target_id = agent.decide_action("Log into the application", marks)
    
    logging.info(f"\n   🖱️ [PUPPETEER]: Executing {action}() on Element ID [{target_id}]")
    
    # Simulate the UI changing
    del marks["1"] # Cookie banner is gone
    logging.info("\n   📸 [ORCHESTRATOR]: Screen updated. Re-generating Marks...")
    
    # 3. Agent takes the next step
    action, target_id = agent.decide_action("Log into the application", marks)
    logging.info(f"\n   🖱️ [PUPPETEER]: Executing {action}() on Element ID [{target_id}]")

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("LLMs are terrible at interacting with dynamic web UIs using raw HTML or")
    print("CSS selectors. To build a Browser Agent, you must use a Vision-Language")
    print("Model (like GPT-4o) and the 'Set of Marks' technique. The Orchestrator")
    print("draws numbered boxes over every button, and the Agent simply outputs")
    print("tool calls like `click(id=3)`. This bridges the gap between text and GUI.")

if __name__ == "__main__":
    print("\n=== TOPIC 15-11: BROWSER AGENTS ===\n")
    run_browser_demo()
