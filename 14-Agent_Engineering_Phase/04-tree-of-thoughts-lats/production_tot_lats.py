import logging

# --- PREREQUISITES ---
# (We simulate Tree of Thoughts (ToT) / LATS evaluation)

logging.basicConfig(level=logging.INFO, format='%(message)s')

def simulate_llm_branch_generation():
    """Instead of 1 answer, the LLM generates 3 distinct approaches."""
    logging.info("   🧠 [LLM]: Generating 3 possible branches of reasoning...")
    return [
        {"id": "A", "approach": "Use a regular expression.", "score": 0},
        {"id": "B", "approach": "Use a standard string split.", "score": 0},
        {"id": "C", "approach": "Import a heavy NLP library.", "score": 0}
    ]

def simulate_llm_critic(branch: dict):
    """An LLM Critic explicitly scores the viability of each branch."""
    logging.info(f"      🤔 [CRITIC]: Evaluating Branch {branch['id']} ({branch['approach']})")
    
    if branch["id"] == "A":
        logging.info("         -> Regex is fast but brittle for this edge case. Score: 5/10")
        return 5
    elif branch["id"] == "B":
        logging.info("         -> String split is robust, fast, and native. Score: 9/10")
        return 9
    else:
        logging.info("         -> Heavy NLP library is overkill and slow. Score: 2/10")
        return 2

def run_tot_demo():
    print("\n" + "=" * 50)
    print("🚀 TREE OF THOUGHTS (ToT) / LATS")
    print("=" * 50)
    
    logging.info("▶️ [USER]: 'Extract the domain names from this messy log file.'\n")
    
    # 1. Generate Branches
    branches = simulate_llm_branch_generation()
    print("")
    
    # 2. Evaluate Branches (The 'Tree Search')
    for b in branches:
        b["score"] = simulate_llm_critic(b)
        
    # 3. Select the Best Path
    best_branch = max(branches, key=lambda x: x["score"])
    
    logging.info(f"\n   ✅ [SYSTEM]: Selected Branch {best_branch['id']} as the optimal path.")
    logging.info(f"   🧠 [LLM]: Now executing code based on: '{best_branch['approach']}'")

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("Standard agents are greedy: they take the first idea they think of and")
    print("run with it. If it's a bad idea, they fail. Tree of Thoughts (ToT) forces")
    print("the AI to brainstorm multiple paths, explicitly score them, and pick the")
    print("best one BEFORE executing any tools. It is highly token-expensive, but")
    print("is required for complex reasoning tasks (like solving algorithmic math).")

if __name__ == "__main__":
    print("\n=== TOPIC 14-04: TREE OF THOUGHTS ===\n")
    run_tot_demo()
