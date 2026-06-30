import logging
import time
import json

# --- PREREQUISITES ---
# (We build a zero-framework Minimal Agent Workbench)

logging.basicConfig(level=logging.INFO, format='%(message)s')

def mock_get_weather(location: str) -> str:
    """A raw Python tool. No Langchain `@tool` decorator."""
    logging.info(f"      ☁️ [EXEC]: Fetching weather for {location}...")
    time.sleep(0.5)
    return "65 degrees and rainy."

class MinimalWorkbench:
    """A raw, framework-free execution loop."""
    def __init__(self):
        # We manually manage state
        self.messages = [
            {"role": "system", "content": "You are a helpful assistant. You have one tool: get_weather(location). If you need weather, output exactly: TOOL: get_weather|LOCATION"}
        ]
        
    def simulate_llm(self) -> str:
        """Simulates raw SDK call (e.g. client.chat.completions.create)"""
        logging.info("   🧠 [RAW LLM]: Generating response...")
        time.sleep(1)
        
        last_msg = self.messages[-1]["content"]
        
        # Hardcoded simulation of LLM generation
        if "weather in Seattle" in last_msg:
            return "TOOL: get_weather|Seattle"
        elif "65 degrees" in last_msg:
            return "The weather in Seattle is 65 degrees and rainy."
        return "I can only help with the weather."

    def run_loop(self, user_input: str):
        self.messages.append({"role": "user", "content": user_input})
        logging.info(f"\n▶️ [USER]: '{user_input}'")
        
        # The Bare-Bones ReAct Loop
        for _ in range(5):
            response = self.simulate_llm()
            self.messages.append({"role": "assistant", "content": response})
            
            # Check for Tool Call
            if response.startswith("TOOL:"):
                logging.info(f"   🔀 [ROUTER]: Tool call detected: {response}")
                _, args = response.split("|")
                
                # Execute Tool
                tool_result = mock_get_weather(args)
                
                # Append result and continue loop
                self.messages.append({"role": "system", "content": f"TOOL_RESULT: {tool_result}"})
                
            else:
                # Final Answer
                logging.info(f"\n✅ [FINAL OUTPUT]: {response}")
                break

def run_workbench_demo():
    print("\n" + "=" * 50)
    print("🚀 MINIMAL AGENT WORKBENCH")
    print("=" * 50)
    
    workbench = MinimalWorkbench()
    workbench.run_loop("What is the weather in Seattle?")
    
    print("\n" + "=" * 50)
    print("📈 ARCHITECTURE TAKEAWAY")
    print("=" * 50)
    print("Before writing complex LangGraph state machines, ALWAYS prove your")
    print("use case in a zero-framework Minimal Workbench. If the raw LLM cannot")
    print("handle the logic in a simple Python while-loop, a complex framework")
    print("will not magically fix it.")

if __name__ == "__main__":
    print("\n=== TOPIC 14-32: MINIMAL WORKBENCH ===\n")
    run_workbench_demo()
