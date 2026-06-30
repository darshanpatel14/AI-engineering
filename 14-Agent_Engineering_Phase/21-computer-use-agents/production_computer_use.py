import logging
import time

# --- PREREQUISITES ---
# (We simulate the Claude Computer Use pattern)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class SimulatedVirtualDesktop:
    def __init__(self):
        self.browser_open = False
        self.url = ""
        
    def take_screenshot(self):
        logging.info("   📸 [OS]: Taking screenshot...")
        if not self.browser_open:
            return "[Screenshot Image: Desktop showing Chrome icon at X:100, Y:200]"
        elif self.url == "":
            return "[Screenshot Image: Browser open. URL bar is empty.]"
        else:
            return f"[Screenshot Image: Website {self.url} loaded. Weather is 72F.]"
            
    def mouse_click(self, x: int, y: int):
        logging.info(f"   🖱️ [OS]: Mouse clicked at ({x}, {y})")
        if x == 100 and y == 200:
            self.browser_open = True
            
    def keyboard_type(self, text: str):
        logging.info(f"   ⌨️ [OS]: Typed '{text}'")
        if self.browser_open:
            self.url = text

def simulate_vlm_agent(screenshot_desc: str, desktop: SimulatedVirtualDesktop):
    """The Agent looks at the screenshot and decides what to do."""
    logging.info(f"   🤖 [VLM AGENT]: Looking at screenshot -> {screenshot_desc}")
    
    if "Desktop showing Chrome" in screenshot_desc:
        logging.info("   🧠 [VLM AGENT]: I see Chrome. Clicking it.")
        desktop.mouse_click(100, 200)
    elif "URL bar is empty" in screenshot_desc:
        logging.info("   🧠 [VLM AGENT]: Browser is open. Typing URL.")
        desktop.keyboard_type("weather.com")
    elif "72F" in screenshot_desc:
        logging.info("   🧠 [VLM AGENT]: Found the data!")
        return "The weather is 72F."
        
    return None

def run_computer_use_demo():
    print("\n" + "=" * 50)
    print("🚀 COMPUTER USE AGENTS (GUI AUTOMATION)")
    print("=" * 50)
    
    desktop = SimulatedVirtualDesktop()
    
    logging.info("▶️ [USER TASK]: 'Check the weather.'")
    
    # The Action Loop
    for step in range(1, 4):
        print(f"\n--- STEP {step} ---")
        # 1. Observe (Screenshot)
        screenshot = desktop.take_screenshot()
        
        # 2. Reason & Act (VLM Output)
        result = simulate_vlm_agent(screenshot, desktop)
        
        if result:
            logging.info(f"\n   ✅ [FINAL AGENT OUTPUT]: {result}")
            break
        
        time.sleep(1)

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("Computer Use Agents do not use APIs. They use standard GUI apps exactly")
    print("like a human does. By providing a 'take_screenshot' tool and a 'click(x,y)'")
    print("tool, Vision-Language Models (like Claude 3.5) can visually navigate any")
    print("software. This is powerful for legacy enterprise systems, but extremely")
    print("brittle compared to JSON APIs.")

if __name__ == "__main__":
    print("\n=== TOPIC 14-21: COMPUTER USE ===\n")
    run_computer_use_demo()
