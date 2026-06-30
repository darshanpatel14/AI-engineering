import logging

# --- PREREQUISITES ---
# (We simulate how an LLM uses the JSON Schema Description to route logic)

logging.basicConfig(level=logging.INFO, format='%(message)s')

def simulate_llm_routing(user_prompt: str, tools_schema: list):
    """
    The LLM reads the 'description' field of every tool to figure out which one to use.
    """
    logging.info(f"   👤 [USER]: '{user_prompt}'")
    
    # The LLM pattern matches the user prompt against the tool descriptions.
    if "email" in user_prompt.lower():
        logging.info("   🧠 [LLM]: The 'send_email' tool description matches this intent!")
        return "send_email"
    elif "price" in user_prompt.lower():
        logging.info("   🧠 [LLM]: The 'get_stock_price' tool description matches this intent!")
        return "get_stock_price"
    else:
        logging.info("   🧠 [LLM]: No tools match this intent. Replying in plain text.")
        return "text_response"

def run_function_calling_demo():
    print("\n" + "=" * 50)
    print("🚀 FUNCTION CALLING (JSON SCHEMAS)")
    print("=" * 50)
    
    # In JS, you would use Zod: `z.object({ ticker: z.string().describe("...") })`
    tools = [
        {
            "name": "send_email",
            "description": "Sends an email to a user. Use this when asked to contact someone.",
            "parameters": {"type": "object", "properties": {"address": {"type": "string"}}}
        },
        {
            "name": "get_stock_price",
            "description": "Fetches LIVE stock prices. DO NOT use for historical data.",
            "parameters": {"type": "object", "properties": {"ticker": {"type": "string"}}}
        }
    ]
    
    logging.info("▶️ [SCENARIO A: CLEAR INTENT]")
    simulate_llm_routing("What is the price of Apple?", tools)
    
    logging.info("\n▶️ [SCENARIO B: ANOTHER CLEAR INTENT]")
    simulate_llm_routing("Contact john@example.com", tools)
    
    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("Defining tools isn't just about data types. The 'name' and 'description'")
    print("of the tool are literally injected into the LLM's prompt. If your tools")
    print("have bad names (e.g., 'func1', 'helper_util'), the LLM will hallucinate")
    print("and fail to call them. Write your tool descriptions like you are explaining")
    print("the function to a junior developer.")

if __name__ == "__main__":
    print("\n=== TOPIC 13-02: FUNCTION CALLING ===\n")
    run_function_calling_demo()
