import logging

# --- PREREQUISITES ---
# (We simulate a Routing Layer to save costs and reduce LLM confusion)

logging.basicConfig(level=logging.INFO, format='%(message)s')

def simulate_cheap_router_llm(user_prompt: str):
    """
    Cost: $0.0001 per call.
    Goal: Categorize the intent. Does not execute tools.
    """
    logging.info("   🧠 [ROUTER (GPT-4o-mini)]: Analyzing intent...")
    if "vacation" in user_prompt.lower():
        return "HR_TOOLS"
    elif "sql" in user_prompt.lower() or "database" in user_prompt.lower():
        return "DEV_TOOLS"
    return "GENERAL_CHAT"

def simulate_specialist_llm(user_prompt: str, category: str):
    """
    Cost: $0.01 per call.
    Goal: Execute the specific tools for that category.
    """
    if category == "HR_TOOLS":
        logging.info("   🧠 [SPECIALIST (Claude 3.5 Sonnet)]: Loaded 3 HR Tool Schemas.")
        logging.info("      Executing tool: check_vacation_balance()")
        return "You have 12 vacation days left."
        
    elif category == "DEV_TOOLS":
        logging.info("   🧠 [SPECIALIST (Claude 3.5 Sonnet)]: Loaded 15 Dev Tool Schemas.")
        logging.info("      Executing tool: generate_sql()")
        return "SELECT * FROM users;"
        
    else:
        logging.info("   🧠 [GENERAL (Llama 3)]: No tools loaded. Just chatting.")
        return "Hello! How can I help you today?"

def run_routing_demo():
    print("\n" + "=" * 50)
    print("🚀 LLM ROUTING LAYER (COST & ACCURACY OPTIMIZATION)")
    print("=" * 50)
    
    queries = [
        "I need to query the user database.",
        "How many vacation days do I have?",
        "Hi there!"
    ]
    
    for query in queries:
        logging.info(f"\n▶️ [USER]: '{query}'")
        
        # 1. Fast, Cheap Routing
        route = simulate_cheap_router_llm(query)
        logging.info(f"   🔀 [ROUTED TO]: {route}")
        
        # 2. Heavy, Expensive Execution (Only with the relevant tools)
        result = simulate_specialist_llm(query, route)
        logging.info(f"   ✅ [FINAL]: {result}")

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("Never dump 50 tool schemas into a single prompt. It degrades the LLM's")
    print("attention mechanism and costs a fortune in input tokens. Always use a")
    print("Routing Layer (like Semantic Router or a cheap LLM) to categorize the")
    print("user's intent first, and then load ONLY the necessary 5-10 tools into")
    print("the context window of the expensive execution model.")

if __name__ == "__main__":
    print("\n=== TOPIC 13-21: ROUTING LAYER ===\n")
    run_routing_demo()
