import logging

# --- PREREQUISITES ---
# (We simulate the ReAct [Reasoning + Acting] Pattern)

logging.basicConfig(level=logging.INFO, format='%(message)s')

def simulate_standard_agent(user_prompt: str):
    """
    Standard Agent immediately outputs JSON without thinking.
    Higher chance of hallucinating the wrong tool.
    """
    logging.info("   ▶️ [STANDARD AGENT (No ReAct)]")
    # It might see 'Apple' and instantly guess stock price, missing the context.
    json_output = {"tool": "get_stock_price", "ticker": "AAPL"}
    logging.info(f"      LLM instantly generated: {json_output}")

def simulate_react_agent(user_prompt: str):
    """
    ReAct Agent is forced to write a 'Thought' block first.
    This acts as a scratchpad, aligning its attention mechanism.
    """
    logging.info("\n   ▶️ [REACT AGENT (Thinking Out Loud)]")
    
    thought = (
        "Thought: The user mentioned 'Apple', but they also said 'How many calories'. "
        "Therefore, they are asking about the fruit, not the tech company. "
        "I should use the nutrition database, not the stock market API."
    )
    logging.info(f"      🧠 LLM generated: '{thought}'")
    
    json_output = {"tool": "get_nutrition_data", "food": "apple"}
    logging.info(f"      🛠️ LLM generated action: {json_output}")

def run_react_demo():
    print("\n" + "=" * 50)
    print("🚀 THE REACT PATTERN (REASONING + ACTING)")
    print("=" * 50)
    
    ambiguous_prompt = "How many calories are in an Apple?"
    logging.info(f"👤 [USER]: '{ambiguous_prompt}'\n")
    
    simulate_standard_agent(ambiguous_prompt)
    simulate_react_agent(ambiguous_prompt)

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("If your Agent keeps picking the wrong tools or messing up JSON arguments,")
    print("inject this into your System Prompt: 'Before you output a tool call, you")
    print("MUST output a paragraph explaining your reasoning starting with THOUGHT:'.")
    print("This simple hack (ReAct) forces the neural network to align its logic")
    print("before it commits to a structured JSON output.")

if __name__ == "__main__":
    print("\n=== TOPIC 14-02: THE REACT PATTERN ===\n")
    run_react_demo()
