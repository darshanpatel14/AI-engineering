import logging
import json

# --- PREREQUISITES ---
# (We simulate the 3-step Tool Interface Dance)

logging.basicConfig(level=logging.INFO, format='%(message)s')

def get_weather_api(location: str):
    """The physical tool (External API)"""
    logging.info(f"   ⚙️ [SERVER EXECUTION]: Fetching weather for {location}...")
    if "Tokyo" in location:
        return "Heavy rain and 15°C"
    return "Sunny and 25°C"

def simulate_llm_tool_decision(user_prompt: str, available_tools: list):
    """The LLM decides whether to speak English or use a tool."""
    logging.info("   🧠 [LLM]: Analyzing user prompt and available tools...")
    
    if "weather" in user_prompt.lower():
        # LLM stops generating text and outputs JSON instead
        tool_call = {
            "type": "function",
            "function": {
                "name": "get_weather",
                "arguments": json.dumps({"location": "Tokyo, Japan"})
            }
        }
        logging.info(f"   🤖 [LLM OUTPUT]: I need to use a tool! -> {tool_call['function']['name']}")
        return tool_call
    else:
        return "I am just a helpful AI."

def run_tool_interface_demo():
    print("\n" + "=" * 50)
    print("🚀 THE TOOL INTERFACE (GIVING AI HANDS)")
    print("=" * 50)
    
    tools = [
        {"name": "get_weather", "description": "Get current weather"}
    ]
    
    user_query = "Will I need an umbrella in Tokyo today?"
    logging.info(f"▶️ [USER]: {user_query}")
    
    # 1. LLM Decision
    llm_output = simulate_llm_tool_decision(user_query, tools)
    
    if type(llm_output) == dict and llm_output["type"] == "function":
        # 2. Server Execution
        func_name = llm_output["function"]["name"]
        args = json.loads(llm_output["function"]["arguments"])
        
        if func_name == "get_weather":
            api_result = get_weather_api(args["location"])
            
            # 3. Final Answer
            logging.info(f"   🧠 [LLM FINAL]: Based on the tool result '{api_result}', yes, you will need an umbrella in Tokyo!")

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("The LLM doesn't actually 'execute' anything. It just outputs a JSON string.")
    print("You (the JS/Python Developer) are responsible for catching that JSON, parsing")
    print("it, running the actual database query or API call, and handing the data")
    print("back to the LLM. This is the foundation of all Agentic AI.")

if __name__ == "__main__":
    print("\n=== TOPIC 13-01: THE TOOL INTERFACE ===\n")
    run_tool_interface_demo()
