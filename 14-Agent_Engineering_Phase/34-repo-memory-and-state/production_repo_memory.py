import logging

# --- PREREQUISITES ---
# (We simulate how an Agent retrieves code from a massive repository)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class SimulatedRepoMemory:
    """An index of the repository to prevent context window saturation."""
    def __init__(self):
        # 1. The Skeleton (Always in Context)
        self.file_tree = [
            "src/index.js",
            "src/api/stripe.js",
            "src/utils/math.js"
        ]
        
        # 2. The Map (AST Index)
        self.symbol_index = {
            "processPayment": "src/api/stripe.js",
            "calculateTax": "src/utils/math.js"
        }
        
        # Simulated File System
        self.files = {
            "src/api/stripe.js": "function processPayment(amt) { ... }",
            "src/utils/math.js": "function calculateTax(amt) { return amt * 0.2; }"
        }

    def search_symbol(self, symbol_name: str):
        """Simulates 'Cmd + Click' jump to definition."""
        logging.info(f"   🔍 [REPO MEMORY]: Searching AST Index for '{symbol_name}'...")
        file_path = self.symbol_index.get(symbol_name)
        if file_path:
            logging.info(f"      -> Found in {file_path}. Loading file into context.")
            return self.files[file_path]
        return None

def simulate_agent_navigation(repo: SimulatedRepoMemory):
    logging.info("   🤖 [AGENT]: I need to fix the tax calculation bug.")
    
    # The agent doesn't load all 100,000 files.
    # It uses a tool to search the Index for the function it needs.
    target_code = repo.search_symbol("calculateTax")
    
    if target_code:
        logging.info(f"   🧠 [AGENT]: I only loaded 50 tokens into my context window!")
        logging.info(f"      -> Context: {target_code}")
        return "Bug fixed."

def run_repo_memory_demo():
    print("\n" + "=" * 50)
    print("🚀 REPO MEMORY AND STATE")
    print("=" * 50)
    
    repo = SimulatedRepoMemory()
    
    logging.info("▶️ [SCENARIO]: Agent needs to fix a bug in a 1,000 file project.\n")
    
    simulate_agent_navigation(repo)

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("You cannot stuff a whole codebase into an LLM. You must provide the Agent")
    print("with 'Repo Memory'. This involves giving the Agent tools to search a")
    print("Vector DB and an Abstract Syntax Tree (AST) Index so it can dynamically")
    print("load only the 2 or 3 files it actually needs to edit. This mimics how a")
    print("human developer uses a search bar in VSCode.")

if __name__ == "__main__":
    print("\n=== TOPIC 14-34: REPO MEMORY ===\n")
    run_repo_memory_demo()
