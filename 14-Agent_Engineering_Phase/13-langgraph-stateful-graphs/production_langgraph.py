import logging
import time

# --- PREREQUISITES ---
# (We simulate the LangGraph Stateful Graph pattern)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class GraphState:
    """The central state that gets passed from Node to Node."""
    def __init__(self):
        self.code = ""
        self.error = None
        self.attempts = 0

def node_coder(state: GraphState):
    logging.info(f"   🟢 [NODE: CODER]: Generating code... (Attempt {state.attempts + 1})")
    state.attempts += 1
    
    if state.attempts == 1:
        state.code = "print(1/0)" # Intentional bug
    else:
        state.code = "print(1/1)" # Fixed code
    
    return state

def node_tester(state: GraphState):
    logging.info("   🟢 [NODE: TESTER]: Running code...")
    if "/0" in state.code:
        logging.error("      -> Error: ZeroDivisionError")
        state.error = "ZeroDivisionError"
    else:
        logging.info("      -> Success!")
        state.error = None
    return state

def edge_router(state: GraphState):
    """Conditional Logic: Decides the next Node."""
    logging.info("   🔀 [EDGE: ROUTER]: Evaluating state...")
    if state.error is not None:
        if state.attempts >= 3:
            logging.warning("      -> Max attempts reached. Routing to END.")
            return "END"
        logging.warning("      -> Error found. Routing back to CODER.")
        return "node_coder"
    else:
        logging.info("      -> Code is clean. Routing to END.")
        return "END"

def run_graph_demo():
    print("\n" + "=" * 50)
    print("🚀 LANGGRAPH (STATEFUL GRAPHS)")
    print("=" * 50)
    
    # Initialize State
    state = GraphState()
    current_node = "node_coder"
    
    # The Graph Execution Engine
    while current_node != "END":
        if current_node == "node_coder":
            state = node_coder(state)
            current_node = "node_tester" # Linear transition
            
        elif current_node == "node_tester":
            state = node_tester(state)
            current_node = edge_router(state) # Conditional transition
            
        time.sleep(1)

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("Don't write complex Agent architectures using standard `if/else` Python")
    print("scripts. Use a Graph framework (like LangGraph). It forces you to define")
    print("clear 'Nodes' (workers) and 'Edges' (logic routes) that mutate a single,")
    print("checkpointable 'State'. This allows for time-travel debugging, parallel")
    print("execution, and safe Human-in-the-Loop pausing.")

if __name__ == "__main__":
    print("\n=== TOPIC 14-13: LANGGRAPH ===\n")
    run_graph_demo()
