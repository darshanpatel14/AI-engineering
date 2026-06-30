import logging

# --- PREREQUISITES ---
# (We simulate a safe Tool Abstraction Layer for an Agent)

logging.basicConfig(level=logging.INFO, format='%(message)s')

def raw_database_query(query: str):
    """The raw physical tool. It might return massive data or crash."""
    if "users" in query:
        # Returns 50,000 rows. This will crash an LLM context window!
        return "Row 1, Row 2, " * 25000 
    else:
        # Simulates a physical crash (e.g., DB disconnected)
        raise Exception("Database Connection Lost (Error 500)")

def safe_tool_executor(tool_call: dict):
    """
    The Abstraction Layer. This sits between the LLM and the real world.
    It protects the LLM from crashing.
    """
    logging.info(f"   ⚙️ [TOOL LAYER]: Executing {tool_call['name']}...")
    
    try:
        if tool_call["name"] == "query_db":
            raw_result = raw_database_query(tool_call["args"])
            
            # 1. Protection: Context Truncation
            MAX_CHARS = 100
            if len(raw_result) > MAX_CHARS:
                logging.warning("      ⚠️ Result too large! Truncating to protect LLM context...")
                return raw_result[:MAX_CHARS] + "... [TRUNCATED FOR CONTEXT WINDOW]"
                
            return raw_result
            
    except Exception as e:
        # 2. Protection: Graceful Error Handling
        logging.error(f"      🚨 Raw Tool Crashed: {str(e)}")
        logging.info("      Converting crash into a readable string for the LLM.")
        return f"Tool Execution Failed: {str(e)}. Please try a different approach."

def run_tool_layer_demo():
    print("\n" + "=" * 50)
    print("🚀 TOOL USE (ABSTRACTION AND SAFETY)")
    print("=" * 50)
    
    logging.info("▶️ [SCENARIO A: PREVENTING CONTEXT EXPLOSION]")
    # LLM asks for way too much data
    llm_call_1 = {"name": "query_db", "args": "SELECT * FROM users"}
    safe_result_1 = safe_tool_executor(llm_call_1)
    logging.info(f"   🧠 [LLM SEES]: {safe_result_1}\n")
    
    logging.info("▶️ [SCENARIO B: PREVENTING AGENT CRASHES]")
    # LLM queries a broken database
    llm_call_2 = {"name": "query_db", "args": "SELECT * FROM broken_table"}
    safe_result_2 = safe_tool_executor(llm_call_2)
    logging.info(f"   🧠 [LLM SEES]: {safe_result_2}")

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("Never pass raw tool results directly back into the Agent's prompt.")
    print("The real world is messy: APIs return 10MB of JSON, databases crash,")
    print("and network requests time out. Your 'Tool Abstraction Layer' must catch")
    print("these exceptions and truncate massive strings so the LLM can gracefully")
    print("read the error and try a different tool without crashing the entire system.")

if __name__ == "__main__":
    print("\n=== TOPIC 14-06: TOOL ABSTRACTION ===\n")
    run_tool_layer_demo()
