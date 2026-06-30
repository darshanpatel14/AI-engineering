import logging

# --- PREREQUISITES ---
# (We simulate a Scope Contract preventing Scope Creep)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class ScopeEnforcer:
    def __init__(self):
        self.whitelisted_files = []
        
    def set_contract(self, contract_json: dict):
        logging.info("   📝 [SYSTEM]: Establishing Scope Contract...")
        self.whitelisted_files = contract_json.get("target_files", [])
        logging.info(f"      -> Allowed Files: {self.whitelisted_files}")
        
    def attempt_file_write(self, file_name: str, new_code: str):
        logging.info(f"   ⚙️ [AGENT]: Attempting to edit '{file_name}'...")
        
        # Physical Enforcement!
        if file_name not in self.whitelisted_files:
            logging.error(f"      🚨 [BLOCKED]: '{file_name}' is not in the Scope Contract!")
            logging.error("      🚨 Rejecting edit to prevent Scope Creep.")
            return False
            
        logging.info("      ✅ [SUCCESS]: Edit allowed.")
        return True

def run_scope_demo():
    print("\n" + "=" * 50)
    print("🚀 SCOPE CONTRACTS (PREVENTING SCOPE CREEP)")
    print("=" * 50)
    
    enforcer = ScopeEnforcer()
    
    logging.info("▶️ [USER]: 'Fix the padding in Header.tsx'\n")
    
    # 1. Agent plans its work and outputs a Contract
    simulated_contract = {
        "intent": "Update CSS padding",
        "target_files": ["Header.tsx"]
    }
    enforcer.set_contract(simulated_contract)
    
    print("")
    
    # 2. Agent does its actual job
    enforcer.attempt_file_write("Header.tsx", "padding: 20px")
    
    # 3. Agent gets distracted and tries to be "helpful"
    logging.info("\n   🤖 [AGENT]: I noticed package.json is outdated. I will fix it too.")
    enforcer.attempt_file_write("package.json", '"react": "^18.0.0"')

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("LLMs suffer from extreme 'Helpfulness Bias'. If they see a problem they")
    print("weren't asked to fix, they will try to fix it, often destroying the")
    print("app in the process. You must force the Agent to output a JSON 'Scope")
    print("Contract' listing exactly which files it intends to touch. The Workbench")
    print("must physically reject writes to any file not on that whitelist.")

if __name__ == "__main__":
    print("\n=== TOPIC 14-36: SCOPE CONTRACTS ===\n")
    run_scope_demo()
