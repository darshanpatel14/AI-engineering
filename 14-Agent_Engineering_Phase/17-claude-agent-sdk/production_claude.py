import logging
import time

# --- PREREQUISITES ---
# (We simulate the Claude Computer Use Loop)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class VirtualDesktop:
    """Simulates the X11 Display environment inside the Docker container."""
    def take_screenshot(self) -> str:
        logging.info("   📸 [ENVIRONMENT]: Taking screenshot of virtual display...")
        time.sleep(0.5)
        return "<binary_image_data_of_firefox_homepage>"
        
    def execute_computer_action(self, action: str, params: dict):
        logging.info(f"   🖱️ [ENVIRONMENT]: Executing OS Action: {action} with {params}")
        time.sleep(0.5)

class ClaudeAgent:
    """Simulates Claude 3.5 Sonnet processing Computer Use."""
    def __init__(self, desktop: VirtualDesktop):
        self.desktop = desktop
        self.step = 0
        
    def act(self, prompt: str):
        logging.info(f"\n▶️ [USER]: '{prompt}'")
        
        while self.step < 3:
            self.step += 1
            logging.info(f"\n--- CLAUDE TURN {self.step} ---")
            
            # 1. Observation
            screenshot = self.desktop.take_screenshot()
            
            # 2. Reasoning (Vision)
            logging.info("   🧠 [CLAUDE VISION]: Analyzing screenshot...")
            time.sleep(1)
            
            # 3. Action
            if self.step == 1:
                logging.info("   🧠 [CLAUDE]: I see the browser icon. I need to click it.")
                self.desktop.execute_computer_action("mouse_move", {"x": 100, "y": 200})
                self.desktop.execute_computer_action("left_click", {})
            elif self.step == 2:
                logging.info("   🧠 [CLAUDE]: The browser is open. I need to type the URL.")
                self.desktop.execute_computer_action("type", {"text": "https://news.ycombinator.com"})
                self.desktop.execute_computer_action("key", {"text": "Return"})
            elif self.step == 3:
                logging.info("   🧠 [CLAUDE]: I see the HackerNews homepage. Task complete.")
                break
                
        logging.info("\n✅ [FINAL OUTPUT]: I have navigated to HackerNews.")


def run_claude_demo():
    print("\n" + "=" * 50)
    print("🚀 CLAUDE SDK (COMPUTER USE)")
    print("=" * 50)
    
    desktop = VirtualDesktop()
    agent = ClaudeAgent(desktop)
    
    agent.act("Open the browser and go to HackerNews.")
    
    print("\n" + "=" * 50)
    print("📈 ARCHITECTURE TAKEAWAY")
    print("=" * 50)
    print("Instead of writing a custom `search_web()` Python tool, the Claude SDK")
    print("gives the Agent generic primitives (mouse, keyboard, bash). The Agent")
    print("uses its Multimodal Vision capabilities to literally look at the screen")
    print("and use software exactly like a human does.")

if __name__ == "__main__":
    print("\n=== TOPIC 14-17: CLAUDE AGENT SDK ===\n")
    run_claude_demo()
