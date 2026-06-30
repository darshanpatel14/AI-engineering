import logging
import time

# --- PREREQUISITES ---
# (We simulate the Claude Agent SDK 'Raw Execution' pattern)

logging.basicConfig(level=logging.INFO, format='%(message)s')

def bash_execute_tool(script_content: str):
    """
    A generalized tool. Instead of 'get_weather()', Claude just writes
    a script to get the weather and executes it here.
    """
    logging.info(f"   ⚙️ [BASH ENVIRONMENT]: Executing raw script...")
    
    # We simulate a timeout protection mechanism
    if "while True" in script_content:
        logging.error("      🚨 [SYSTEM]: Script exceeded 5-second timeout! SIGKILL sent.")
        return "Error: Execution Timeout. Your script got stuck in a loop."
        
    if "requests.get" in script_content:
        time.sleep(1)
        return "HTTP 200: Weather is Sunny."
        
    return "Execution successful."

def simulate_claude_agent(user_prompt: str):
    """Claude prefers to write code to solve problems dynamically."""
    logging.info(f"\n   🤖 [CLAUDE]: Processing user request: '{user_prompt}'")
    
    # Claude doesn't look for a 'get_weather' tool. It writes one.
    python_script = """
import requests
response = requests.get('https://api.weather.com/nyc')
print(response.text)
    """
    logging.info(f"   🧠 [CLAUDE]: I don't have a weather tool. I will write a script to fetch it.")
    logging.info(f"   🧠 [CLAUDE]: Calling tool -> bash_execute(script_content)")
    
    # Claude uses its one generalized tool
    result = bash_execute_tool(python_script)
    logging.info(f"   ✅ [CLAUDE]: The terminal returned: '{result}'")
    return "The weather in NYC is Sunny."

def run_claude_sdk_demo():
    print("\n" + "=" * 50)
    print("🚀 CLAUDE AGENT SDK (BASH EXECUTION PATTERN)")
    print("=" * 50)
    
    simulate_claude_agent("What is the weather in NYC?")
    
    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("The Claude Agent architecture relies heavily on giving the LLM a generic")
    print("'bash_execute' tool inside a secure Docker container, rather than building")
    print("hundreds of specific API tools. Claude is smart enough to dynamically")
    print("write Python/Curl scripts to accomplish its goals. You just need to")
    print("ensure your bash tool has strict timeouts to prevent zombie processes.")

if __name__ == "__main__":
    print("\n=== TOPIC 14-17: CLAUDE AGENT SDK ===\n")
    run_claude_sdk_demo()
