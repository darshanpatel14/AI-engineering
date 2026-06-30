import logging

# --- PREREQUISITES ---
# (We simulate Why Models Fail: Context Collapse & Silent Deletions)

logging.basicConfig(level=logging.INFO, format='%(message)s')

def simulate_naive_llm(file_content: str, prompt: str):
    """A naive LLM tries to rewrite a large file and gets lazy."""
    logging.info(f"   🤖 [NAIVE LLM]: Processing request: '{prompt}'")
    
    # The LLM is lazy and drops the middle of the file
    lazy_output = """
import logging

def function_a():
    print("Function A")

# ... (rest of your existing code here) ...

def new_feature():
    print("This is the new feature you asked for!")
    """
    return lazy_output

def simulate_strict_workbench_llm(file_content: str, prompt: str):
    """A constrained Agent uses a strict patch format."""
    logging.info(f"   🤖 [WORKBENCH LLM]: Generating targeted DIFF patch...")
    
    strict_output = """
<<<<
def function_c():
    pass
====
def function_c():
    pass
def new_feature():
    print("This is the new feature you asked for!")
>>>>
    """
    return strict_output

def run_workbench_failures_demo():
    print("\n" + "=" * 50)
    print("🚀 WHY MODELS FAIL (THE SILENT DELETION)")
    print("=" * 50)
    
    mock_file = "1000 lines of complex code"
    user_prompt = "Add a new_feature() to the bottom of the file."
    
    logging.info("▶️ [SCENARIO 1: Standard Chatbot]")
    bad_code = simulate_naive_llm(mock_file, user_prompt)
    if "# ..." in bad_code:
        logging.error("   🚨 [DISASTER]: The LLM just hallucinated '// ... rest of code'.")
        logging.error("   🚨 If the user copy-pastes this, they delete 900 lines of code.")
        
    print("")
    
    logging.info("▶️ [SCENARIO 2: Structured Workbench]")
    good_patch = simulate_strict_workbench_llm(mock_file, user_prompt)
    if "====" in good_patch:
        logging.info("   ✅ [SUCCESS]: The LLM generated a strict Diff Patch.")
        logging.info("   ✅ It only modified the exact lines requested. No data loss.")

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("Do not let LLMs output entire files. They suffer from 'Context Collapse'")
    print("and will lazily omit complex logic (Silent Deletions). To build a Coding")
    print("Agent, you must build a 'Workbench' that forces the LLM to output targeted")
    print("diffs (Search/Replace blocks) rather than full-file rewrites.")

if __name__ == "__main__":
    print("\n=== TOPIC 14-31: WHY MODELS FAIL ===\n")
    run_workbench_failures_demo()
