import logging

# --- PREREQUISITES ---
# (We simulate an LSP providing real-time feedback to the LLM)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class SimulatedLSP:
    def __init__(self):
        self.available_modules = ["react", "express", "math_utils"]
        
    def check_syntax_and_types(self, code_snippet: str):
        logging.info("   🔍 [LSP]: Scanning snippet for compiler errors...")
        
        # 1. Catch Hallucinated Imports
        if "import" in code_snippet:
            module_name = code_snippet.split("from '")[1].split("'")[0]
            if module_name not in self.available_modules:
                return f"LSP Error: Module '{module_name}' does not exist in node_modules."
                
        # 2. Catch Type Mismatches
        if "const age: number = 'ten'" in code_snippet:
            return "LSP Error: Type 'string' is not assignable to type 'number'."
            
        return "OK"

def run_feedback_loop_demo():
    print("\n" + "=" * 50)
    print("🚀 RUNTIME FEEDBACK LOOPS (LSP INTEGRATION)")
    print("=" * 50)
    
    lsp = SimulatedLSP()
    
    logging.info("▶️ [SCENARIO 1: The Hallucinated Import]\n")
    bad_code_1 = "import { sortData } from 'fake_lodash';"
    logging.info(f"   🤖 [AGENT]: (Drafting) {bad_code_1}")
    
    # Intercept mid-generation!
    feedback_1 = lsp.check_syntax_and_types(bad_code_1)
    if feedback_1 != "OK":
        logging.error(f"   🚨 [WORKBENCH]: Intercepted! Feeding back to Agent: '{feedback_1}'")
        logging.info("   🧠 [AGENT]: Ah, my mistake. Let me write a custom sort function instead.")
        
    print("")
    
    logging.info("▶️ [SCENARIO 2: The Type Error]\n")
    bad_code_2 = "const age: number = 'ten';"
    logging.info(f"   🤖 [AGENT]: (Drafting) {bad_code_2}")
    
    feedback_2 = lsp.check_syntax_and_types(bad_code_2)
    if feedback_2 != "OK":
        logging.error(f"   🚨 [WORKBENCH]: Intercepted! Feeding back to Agent: '{feedback_2}'")
        logging.info("   🧠 [AGENT]: Ah, right. `const age: number = 10;`")

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("Do not wait for the Agent to finish writing a 500-line file before you")
    print("test it. Integrate a Language Server Protocol (LSP) into your Agent")
    print("Workbench. Run the LSP against the Agent's code stream in real-time.")
    print("If the Agent hallucinates an import or breaks a Type definition, catch it")
    print("instantly (the 'Red Squiggly Line') to save LLM tokens and prevent cascading logic failures.")

if __name__ == "__main__":
    print("\n=== TOPIC 14-37: RUNTIME FEEDBACK ===\n")
    run_feedback_loop_demo()
