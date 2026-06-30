import logging
import time

# --- PREREQUISITES ---
# (We simulate the raw `while` loop that powers an AI Agent)

logging.basicConfig(level=logging.INFO, format='%(message)s')

def simulate_llm_decision(history: list):
    """Simulates the LLM's brain based on current context."""
    # Step 1
    if len(history) == 1:
        return {"type": "tool_call", "name": "search_db", "args": {"query": "Alice"}}
    # Step 2
    elif len(history) == 3 and "Alice ID: 42" in history[-1]:
        return {"type": "tool_call", "name": "get_balance", "args": {"id": 42}}
    # Step 3
    else:
        return {"type": "text", "content": "Alice's balance is $500."}

def execute_tool(tool_call: dict):
    """Simulates the backend tool execution."""
    if tool_call["name"] == "search_db":
        return "Tool Result: Alice ID: 42"
    elif tool_call["name"] == "get_balance":
        return "Tool Result: $500"
    return "Tool Result: Error"

def run_agent_loop_demo():
    print("\n" + "=" * 50)
    print("🚀 THE AGENT LOOP (REASON-ACT-OBSERVE)")
    print("=" * 50)
    
    # 1. Initialize Context
    conversation_history = ["User: How much money does Alice have?"]
    logging.info(f"▶️ [STARTING CONTEXT]: {conversation_history[0]}")
    
    max_steps = 5
    step_count = 0
    
    # 2. The Core Agent Loop
    while step_count < max_steps:
        step_count += 1
        logging.info(f"\n--- LOOP ITERATION {step_count} ---")
        
        # OBSERVE & THINK
        llm_output = simulate_llm_decision(conversation_history)
        
        # ACT
        if llm_output["type"] == "tool_call":
            logging.info(f"   🧠 [LLM]: Decided to use tool -> {llm_output['name']}({llm_output['args']})")
            
            # EXECUTE
            tool_result = execute_tool(llm_output)
            logging.info(f"   ⚙️ [SYSTEM]: {tool_result}")
            
            # Update History (so the LLM can see it on the next loop)
            conversation_history.append(f"LLM called {llm_output['name']}")
            conversation_history.append(tool_result)
            time.sleep(1) # Simulate API delay
            
        elif llm_output["type"] == "text":
            logging.info(f"   ✅ [LLM]: Finished task. Final Answer -> '{llm_output['content']}'")
            break # Exit the loop!
            
    if step_count >= max_steps:
        logging.error("\n   🚨 [SYSTEM]: Agent hit Max Steps limit! Force quitting to save money.")

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("An Agent is not a magical entity. It is literally just an LLM wrapped in")
    print("a `while(true)` loop. The LLM generates a tool call, the server runs it,")
    print("appends the result to an array, and feeds the array back into the LLM.")
    print("The loop only stops when the LLM decides to output normal text instead")
    print("of a JSON Tool Call. ALWAYS define a max loop count to prevent infinite billing.")

if __name__ == "__main__":
    print("\n=== TOPIC 14-01: THE AGENT LOOP ===\n")
    run_agent_loop_demo()
