import logging

# --- PREREQUISITES ---
# (We simulate Reflexion: Forcing the LLM to critique its own mistakes)

logging.basicConfig(level=logging.INFO, format='%(message)s')

def simulate_llm_coder(attempt: int, reflections: list):
    """The LLM tries to write code. It uses previous reflections to avoid mistakes."""
    logging.info(f"   🧠 [LLM CODER (Attempt {attempt})]: Writing code...")
    
    if len(reflections) > 0:
        logging.info(f"      (Internal Context: I must remember -> '{reflections[-1]}')")
    
    # Attempt 1: The LLM makes a naive mistake
    if attempt == 1:
        return "print(my_array[5])"
        
    # Attempt 2: The LLM actually reads its reflection and fixes the bug!
    if attempt == 2:
        return "if len(my_array) > 5: print(my_array[5])"

def simulate_python_execution(code: str):
    """The Environment returns deterministic results."""
    logging.info(f"   ⚙️ [ENVIRONMENT]: Executing '{code}'...")
    if "len(" not in code:
        return {"status": "error", "message": "IndexError: list index out of range"}
    return {"status": "success", "message": "Code executed perfectly."}

def simulate_llm_reflector(error_message: str):
    """The LLM acts as a Critic, generating 'Verbal RL'."""
    logging.info(f"   🤔 [LLM REFLECTOR]: Analyzing the failure...")
    reflection = "I caused an IndexError. I forgot to check the length of the array before accessing it. I must add a bounds check."
    logging.info(f"      -> Generated Lesson: '{reflection}'")
    return reflection

def run_reflexion_demo():
    print("\n" + "=" * 50)
    print("🚀 REFLEXION (VERBAL REINFORCEMENT LEARNING)")
    print("=" * 50)
    
    reflections = []
    max_attempts = 3
    
    for attempt in range(1, max_attempts + 1):
        print(f"\n--- LOOP ITERATION {attempt} ---")
        
        # 1. Generate Code
        code = simulate_llm_coder(attempt, reflections)
        
        # 2. Execute Code
        result = simulate_python_execution(code)
        
        # 3. Check Result
        if result["status"] == "success":
            logging.info(f"   ✅ [SYSTEM]: Task Complete! {result['message']}")
            break
            
        # 4. REFLECT (Crucial Step!)
        logging.warning(f"   🚨 [SYSTEM]: Code failed with: {result['message']}")
        new_reflection = simulate_llm_reflector(result['message'])
        reflections.append(new_reflection)

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("If you just feed a Python traceback directly back to an LLM, it will")
    print("often hallucinate the exact same broken code over and over. By adding a")
    print("'Reflection Node' to your Agent loop, you force the LLM to explicitly")
    print("write out WHY it failed. This 'Verbal RL' aligns the attention mechanism,")
    print("drastically improving the success rate on the very next attempt.")

if __name__ == "__main__":
    print("\n=== TOPIC 14-03: REFLEXION ===\n")
    run_reflexion_demo()
