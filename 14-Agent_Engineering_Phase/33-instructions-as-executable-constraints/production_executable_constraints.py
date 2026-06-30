import logging

# --- PREREQUISITES ---
# (We simulate Executable Constraints blocking an Agent)

logging.basicConfig(level=logging.INFO, format='%(message)s')

def simulate_agent_generation(attempt: int):
    """The Agent tries to write a React component."""
    logging.info(f"   🤖 [AGENT]: Generating code (Attempt {attempt})...")
    if attempt == 1:
        # Agent ignores the system prompt (Classic LLM behavior)
        return "const Button = () => <button style={{ color: 'red' }}>Click</button>;"
    else:
        # Agent fixes it
        return "const Button = () => <button className='text-red-500'>Click</button>;"

def enforce_no_inline_styles(code_string: str):
    """
    The Executable Constraint!
    This is not a prompt. This is hard Python code enforcing a rule.
    """
    logging.info("   ⚙️ [CONSTRAINT CHECKER]: Scanning Abstract Syntax Tree (AST)...")
    
    if "style={{" in code_string:
        error_msg = (
            "[CONSTRAINT FAILED]: You used inline 'style={{...}}' in your React code.\n"
            "This violates our project guidelines.\n"
            "FIX INSTRUCTION: Remove inline styles and use Tailwind 'className' instead."
        )
        logging.error(f"      🚨 {error_msg.splitlines()[0]}")
        return False, error_msg
        
    logging.info("      ✅ [PASS]: Code follows all project guidelines.")
    return True, ""

def run_constraints_demo():
    print("\n" + "=" * 50)
    print("🚀 EXECUTABLE CONSTRAINTS")
    print("=" * 50)
    
    logging.info("▶️ [SYSTEM PROMPT]: 'Always use Tailwind. Never use inline styles.'\n")
    
    attempt = 1
    max_attempts = 3
    
    # The Workbench Enforcement Loop
    while attempt <= max_attempts:
        agent_code = simulate_agent_generation(attempt)
        
        is_valid, feedback = enforce_no_inline_styles(agent_code)
        
        if is_valid:
            logging.info(f"\n   💾 [WORKBENCH]: Code approved. Committing to disk: {agent_code}")
            break
        else:
            logging.warning(f"   🔁 [WORKBENCH]: Rejecting code. Feeding error back to Agent...")
            # In reality, 'feedback' is appended to the chat history for the next loop.
            attempt += 1

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("You cannot trust an LLM to follow your System Prompts 100% of the time.")
    print("To build a production AI Engineer, you must write 'Executable Constraints'")
    print("(Linters, AST Parsers, Unit Tests) that physically scan the Agent's")
    print("generated code and block the commit if rules are broken. Prompting")
    print("is a suggestion; Code is the law.")

if __name__ == "__main__":
    print("\n=== TOPIC 14-33: EXECUTABLE CONSTRAINTS ===\n")
    run_constraints_demo()
