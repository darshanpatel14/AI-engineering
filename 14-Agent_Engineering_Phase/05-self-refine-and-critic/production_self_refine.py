import logging

# --- PREREQUISITES ---
# (We simulate the Actor-Critic loop to refine outputs)

logging.basicConfig(level=logging.INFO, format='%(message)s')

def simulate_actor_agent(feedback: str = None):
    """The Generator. It tries its best, but often misses edge cases."""
    logging.info("   👨‍💻 [ACTOR]: Writing code...")
    if not feedback:
        return "def divide(a, b): return a / b"
    else:
        logging.info(f"   👨‍💻 [ACTOR]: Refining code based on feedback: '{feedback}'")
        return "def divide(a, b):\n    if b == 0: return 0\n    return a / b"

def simulate_critic_agent(code: str):
    """The Reviewer. Its ONLY job is to find flaws."""
    logging.info("   🧐 [CRITIC]: Reviewing code...")
    
    if "b == 0" not in code:
        feedback = "You missed a ZeroDivisionError. What happens if b is 0? Fix it."
        logging.warning(f"      -> SCORE: 4/10. Feedback: {feedback}")
        return {"pass": False, "feedback": feedback}
    else:
        logging.info("      -> SCORE: 10/10. Code handles edge cases safely.")
        return {"pass": True, "feedback": "Looks good."}

def run_self_refine_demo():
    print("\n" + "=" * 50)
    print("🚀 SELF-REFINE & CRITIC AGENTS")
    print("=" * 50)
    
    max_loops = 3
    feedback = None
    
    for i in range(max_loops):
        print(f"\n--- REFINEMENT LOOP {i+1} ---")
        
        # 1. Actor generates
        code = simulate_actor_agent(feedback)
        logging.info(f"      Code produced: {code}")
        
        # 2. Critic evaluates
        critique = simulate_critic_agent(code)
        
        # 3. Decision
        if critique["pass"]:
            logging.info("\n   ✅ [SYSTEM]: Final Code Approved by Critic.")
            break
        else:
            feedback = critique["feedback"]

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("Never trust the first draft of an LLM. By building a separate 'Critic'")
    print("agent whose entire system prompt is designed to be adversarial, you")
    print("create a self-improving loop (Self-Refine). The Critic catches the")
    print("hallucinations, and the Actor fixes them before the user ever sees it.")

if __name__ == "__main__":
    print("\n=== TOPIC 14-05: SELF-REFINE ===\n")
    run_self_refine_demo()
