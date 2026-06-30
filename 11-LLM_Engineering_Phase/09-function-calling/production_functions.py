import logging
import json

# --- PREREQUISITES ---
# (We simulate the 4-step Function Calling loop)

logging.basicConfig(level=logging.INFO, format='%(message)s')

# 1. The local function (The "Tool" the LLM wants to use)
def get_weather(location: str) -> dict:
    """Mock API call to get weather."""
    logging.info(f"   ⚙️ [APP EXECUTION]: Calling weather API for '{location}'...")
    if location.lower() == "paris":
        return {"temp": 72, "condition": "Sunny"}
    return {"temp": 50, "condition": "Cloudy"}

def simulate_llm_tool_decision(prompt: str) -> dict:
    """Simulates the LLM deciding it needs to use a tool instead of talking."""
    logging.info("   🤖 [LLM]: Analyzing prompt. Realizing I don't know the weather.")
    
    # Instead of a string, the LLM outputs a JSON command
    # JS: `{ name: "get_weather", arguments: { location: "Paris" } }`
    tool_call = {
        "name": "get_weather",
        "arguments": '{"location": "Paris"}'
    }
    return {"type": "tool_call", "data": tool_call}

def simulate_llm_final_answer(tool_result: dict) -> str:
    """Simulates the LLM reading the tool result and generating text."""
    logging.info("   🤖 [LLM]: Reading tool data and generating final response...")
    # Python `dict.get("key")` prevents errors if key is missing (JS: `obj?.key`)
    temp = tool_result.get("temp")
    cond = tool_result.get("condition")
    return f"The current weather in Paris is {temp}°F and {cond}."

def run_function_calling_demo():
    print("\n" + "=" * 50)
    print("🚀 FUNCTION CALLING (TOOL USE)")
    print("=" * 50)
    
    user_prompt = "What is the weather in Paris today?"
    logging.info(f"▶️ [USER]: {user_prompt}\n")
    
    # Step 1: LLM decides to call a tool
    llm_response_1 = simulate_llm_tool_decision(user_prompt)
    
    if llm_response_1["type"] == "tool_call":
        tool_data = llm_response_1["data"]
        logging.info(f"▶️ [LLM REQUESTS TOOL]: {tool_data['name']}")
        
        # Step 2: The Application parses the JSON and runs the local Python/JS code
        args = json.loads(tool_data["arguments"]) # JS: `JSON.parse()`
        
        if tool_data["name"] == "get_weather":
            # Pass the parsed argument into our python function
            result = get_weather(args["location"])
            logging.info(f"   ✅ [TOOL RESULT]: {result}\n")
            
            # Step 3: Send the result BACK to the LLM
            final_output = simulate_llm_final_answer(result)
            logging.info(f"▶️ [FINAL OUTPUT]: {final_output}")

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("LLMs cannot execute code. Function Calling is an orchestration loop.")
    print("You give the LLM a list of your app's functions. If the LLM needs one,")
    print("it pauses and asks you (the App) to run it. You run the code locally,")
    print("and hand the raw data back to the LLM. The LLM then uses that data")
    print("to write a perfect, human-readable answer.")

if __name__ == "__main__":
    print("\n=== TOPIC 11-09: FUNCTION CALLING ===\n")
    run_function_calling_demo()
