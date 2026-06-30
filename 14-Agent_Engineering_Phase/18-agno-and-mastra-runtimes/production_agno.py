import logging

# --- PREREQUISITES ---
# (We simulate the ultra-lightweight Agno framework syntax)

logging.basicConfig(level=logging.INFO, format='%(message)s')

# In reality, Agno provides pre-built tools. We simulate one here.
def duckduckgo_search(query: str) -> str:
    logging.info(f"      ⚙️ [TOOL]: Searching web for '{query}'...")
    return "The stock market is up today."

class SimulatedAgnoAgent:
    """
    Simulates the `Agent` class in Agno (formerly Phidata).
    Notice how memory and tools are natively integrated in the constructor.
    """
    def __init__(self, name: str, role: str, tools: list, add_history_to_messages: bool = True):
        self.name = name
        self.role = role
        self.tools = tools
        self.add_history = add_history_to_messages
        
        # Agno handles DB persistence under the hood automatically
        self.db_memory = []
        
    def print_response(self, prompt: str):
        logging.info(f"\n▶️ [USER]: '{prompt}'")
        
        # 1. Framework automatically loads history from Postgres
        if self.add_history and self.db_memory:
            logging.info("   🧠 [AGNO RUNTIME]: Injected past 5 messages from Postgres.")
            
        # 2. Framework automatically routes to tools
        if "market" in prompt.lower():
            # Automatically maps the tool
            result = self.tools[0]("stock market")
            response = f"Based on my search: {result}"
        else:
            response = "I am a financial agent. How can I help?"
            
        # 3. Framework automatically saves new messages to DB
        self.db_memory.append({"user": prompt, "agent": response})
        logging.info("   💾 [AGNO RUNTIME]: Saved interaction to Postgres.")
        
        logging.info(f"   ✅ [AGENT]: {response}")

def run_agno_demo():
    print("\n" + "=" * 50)
    print("🚀 AGNO & MASTRA RUNTIMES")
    print("=" * 50)
    
    # [ENTERPRISE COMPONENT]: Declarative Agent Definition
    # This is the massive appeal of Agno. You don't write the orchestration loop.
    finance_agent = SimulatedAgnoAgent(
        name="FinanceBot",
        role="You are a Wall Street Analyst.",
        tools=[duckduckgo_search],
        add_history_to_messages=True
    )
    
    finance_agent.print_response("Hello!")
    finance_agent.print_response("How is the market today?")
    
    print("\n" + "=" * 50)
    print("📈 ARCHITECTURE TAKEAWAY")
    print("=" * 50)
    print("Next-Gen runtimes (Agno/Mastra) hide the complexity of LangGraph.")
    print("They provide 'Stateful by Default' Agents, meaning you just declare")
    print("the tools and the memory DB, and the framework manages the ReAct loop,")
    print("the Postgres checkpointer, and the chat history automatically.")

if __name__ == "__main__":
    print("\n=== TOPIC 14-18: AGNO RUNTIME ===\n")
    run_agno_demo()
