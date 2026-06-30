import logging

# --- PREREQUISITES ---
# (We simulate Tree of Thoughts branching and evaluation)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class MockToTLLM:
    def generate_branches(self, current_state: str, num_branches: int = 2) -> list[str]:
        """Generates multiple possible reasoning paths."""
        logging.info(f"   [LLM GENERATING]: Branching out {num_branches} possible paths from state: '{current_state}'")
        if current_state == "Start":
            return ["Path A: Use Regex", "Path B: Use AST Parsing"]
        elif "Regex" in current_state:
            return ["Path A1: Complex Regex (Hard)", "Path A2: Simple Regex (Fails edge cases)"]
        elif "AST" in current_state:
            return ["Path B1: Use python ast module", "Path B2: Use libcst module"]
        return []

    def evaluate_state(self, state: str) -> int:
        """Scores a given node from 1 to 10."""
        score = 0
        if "Regex" in state: score = 4 # Regex is fragile
        if "AST" in state: score = 8   # AST is robust
        if "python ast" in state: score = 10 # Best path
        
        logging.info(f"   🧪 [EVALUATOR]: Scoring state '{state}' -> Score: {score}/10")
        return score

def run_tree_of_thoughts(max_depth: int = 2):
    """
    [ENTERPRISE COMPONENT]: Tree of Thoughts Search Algorithm.
    (This is a highly simplified Breadth-First Search variant of ToT)
    """
    llm = MockToTLLM()
    
    # Initialize the queue with the root node
    current_layer = ["Start"]
    
    for depth in range(1, max_depth + 1):
        logging.info(f"\n--- DEPTH {depth} EXPLORATION ---")
        
        next_layer = []
        # Expand all nodes in the current layer
        for node in current_layer:
            branches = llm.generate_branches(node, num_branches=2)
            next_layer.extend(branches)
            
        # Evaluate all new branches
        scored_nodes = []
        for branch in next_layer:
            score = llm.evaluate_state(branch)
            scored_nodes.append((branch, score))
            
        # [CRITICAL MITIGATION]: Prune the bad branches to prevent token explosion
        # Sort by score descending and keep only the top 1
        scored_nodes.sort(key=lambda x: x[1], reverse=True)
        best_node = scored_nodes[0]
        
        logging.info(f"   ✂️ [PRUNING]: Keeping only the best node: '{best_node[0]}' (Score: {best_node[1]})")
        
        # Set up the next iteration
        current_layer = [best_node[0]]
        
        # If we found a perfect solution, break early
        if best_node[1] == 10:
            logging.info("\n✅ [SUCCESS]: Found optimal solution path!")
            return best_node[0]
            
    return current_layer[0]


def run_tot_demo():
    print("\n" + "=" * 50)
    print("🚀 TREE OF THOUGHTS (ToT)")
    print("=" * 50)
    
    optimal_path = run_tree_of_thoughts()
    
    print(f"\n🏆 Final Selected Path: {optimal_path}")
    
    print("\n" + "=" * 50)
    print("📈 ARCHITECTURE TAKEAWAY")
    print("=" * 50)
    print("ToT replaces the single Chain-of-Thought with a Search Tree.")
    print("By generating multiple options, scoring them, and pruning the bad ones,")
    print("the LLM can solve significantly harder logic problems at the cost of")
    print("exponentially higher token usage.")

if __name__ == "__main__":
    print("\n=== TOPIC 14-04: TREE OF THOUGHTS ===\n")
    run_tot_demo()
