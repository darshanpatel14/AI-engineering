import logging

# --- PREREQUISITES ---
# (We simulate a LangGraph State Machine / Flowchart)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class SimulatedStateMachine:
    def __init__(self):
        # The 'State' is a shared object passed between nodes
        # JS: `let state = { messages: [], tool_called: false, error_count: 0 }`
        self.state = {
            "messages": [],
            "tool_called": False,
            "error_count": 0
        }
        
    def node_llm(self):
        """Simulates an LLM deciding what to do."""
        logging.info("   🤖 [NODE: LLM]: Analyzing state...")
        
        # If the LLM has already called the tool, it should end.
        if self.state["tool_called"]:
            logging.info("      Decision: I have the data. Going to END.")
            return "END"
            
        logging.info("      Decision: I need weather data. Going to TOOL.")
        return "TOOL"
        
    def node_tool(self):
        """Simulates executing a tool."""
        logging.info("   ⚙️ [NODE: TOOL]: Executing weather API...")
        self.state["tool_called"] = True
        
        # Simulate an API error causing a loop
        self.state["error_count"] += 1
        if self.state["error_count"] > 2:
             logging.info("      Result: Tool Succeeded.")
        else:
             logging.info("      Result: Tool Failed (Network Error).")
             
        # After a tool runs, it ALWAYS routes back to the LLM to read the result
        return "LLM"

def run_state_machine_demo():
    print("\n" + "=" * 50)
    print("🚀 STATE MACHINES (LANGGRAPH CONCEPTS)")
    print("=" * 50)
    
    graph = SimulatedStateMachine()
    
    # We start at the LLM node
    current_node = "LLM"
    max_steps = 5 # Safety break to prevent infinite loops!
    step_count = 0
    
    logging.info("▶️ [STARTING GRAPH EXECUTION]")
    
    # Python `while` is identical to JS `while`
    while current_node != "END" and step_count < max_steps:
        step_count += 1
        logging.info(f"\n--- STEP {step_count} ---")
        
        # Conditional Edge Routing
        if current_node == "LLM":
            next_node = graph.node_llm()
        elif current_node == "TOOL":
            next_node = graph.node_tool()
            
        current_node = next_node
        
    if current_node == "END":
         logging.info("\n✅ [GRAPH FINISHED SAFELY]")
    else:
         logging.warning("\n❌ [GRAPH HALTED]: Hit max steps! Prevented infinite loop.")

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("Basic AI Agents use unconstrained 'while(true)' loops to think and act.")
    print("If an API goes down, the Agent might loop forever trying to fix it, burning")
    print("massive amounts of money. State Machines (like LangGraph) force the Agent")
    print("into a strict Flowchart. You can easily add safety breaks (e.g., 'If")
    print("error_count > 3, route to Human_Fallback_Node'), guaranteeing stability in prod.")

if __name__ == "__main__":
    print("\n=== TOPIC 11-16: STATE MACHINES ===\n")
    run_state_machine_demo()
