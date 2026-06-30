import logging

# --- PREREQUISITES ---
# (We simulate Virtual Context Memory [MemGPT Pattern])

logging.basicConfig(level=logging.INFO, format='%(message)s')

class VirtualContextAgent:
    def __init__(self):
        # 1. Main Context (RAM)
        # This is always passed to the LLM on every single turn.
        self.core_memory = {
            "user_persona": "User likes Python.",
            "human_instructions": "Always be concise."
        }
        
        # 2. Archival Storage (Hard Drive / Vector DB)
        # Not passed to the LLM unless explicitly searched for.
        self.archival_db = []
        
        # The rolling conversation window
        self.chat_history = []
        
    def simulate_llm_memory_management(self):
        """The LLM actively decides to edit its own memory."""
        logging.info("   🧠 [LLM]: The user just told me they got a new dog named 'Rex'.")
        logging.info("   🧠 [LLM]: This is an important fact. I will use the 'core_memory_append' tool.")
        
        # LLM calls the tool to update its own RAM
        tool_call = {"tool": "core_memory_append", "block": "user_persona", "data": "User has a dog named Rex."}
        self.execute_tool(tool_call)
        
    def execute_tool(self, tool_call: dict):
        logging.info(f"   ⚙️ [SYSTEM]: Executing {tool_call['tool']}...")
        if tool_call["tool"] == "core_memory_append":
            # Append the new fact to the Core Memory block
            self.core_memory[tool_call["block"]] += f" {tool_call['data']}"
            
    def simulate_context_eviction(self):
        """When the context gets too big, we delete old messages."""
        logging.info(f"   🧹 [SYSTEM]: Chat history exceeded 8,000 tokens. Evicting old messages...")
        # Move old messages to Archival Storage, then clear the rolling history
        self.archival_db.extend(self.chat_history)
        self.chat_history = []
        logging.info(f"   🧹 [SYSTEM]: History cleared. RAM is fresh. Core Memory intact.")

    def print_main_context(self):
        logging.info(f"\n   🖥️ [CURRENT AGENT RAM (Passed to LLM)]:")
        logging.info(f"      Core Memory: {self.core_memory['user_persona']}")
        logging.info(f"      History length: {len(self.chat_history)} messages")

def run_memgpt_demo():
    print("\n" + "=" * 50)
    print("🚀 VIRTUAL CONTEXT (MEMGPT PATTERN)")
    print("=" * 50)
    
    agent = VirtualContextAgent()
    
    logging.info("▶️ [INITIAL STATE]")
    agent.print_main_context()
    
    print("")
    # User shares important info
    agent.simulate_llm_memory_management()
    
    print("")
    # Context window gets full
    agent.chat_history = ["Msg 1", "Msg 2", "Msg 3"]
    agent.simulate_context_eviction()
    
    logging.info("\n▶️ [FINAL STATE]")
    # Notice that even though the chat history was deleted, the LLM still knows about the dog!
    agent.print_main_context()

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("To build an AI companion that runs forever without crashing, you must")
    print("treat the LLM's context window like computer RAM. You give the LLM tools")
    print("to actively write facts to a 'Core Memory' block. When the context window")
    print("gets full, you delete the raw chat history. The LLM retains its persona")
    print("and facts via the Core Memory block, creating the illusion of infinite memory.")

if __name__ == "__main__":
    print("\n=== TOPIC 14-07: MEMORY VIRTUAL CONTEXT ===\n")
    run_memgpt_demo()
