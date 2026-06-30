import logging

# --- PREREQUISITES ---
# (We simulate an Opinionated Agent Runtime like Agno/Phidata)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class OpinionatedAgentRuntime:
    """
    A runtime handles all the hard stuff (memory, routing, tools) for you.
    You just declare what you want.
    """
    def __init__(self, name: str, memory_db: str, tools: list):
        self.name = name
        self.memory_db = memory_db
        self.tools = tools
        logging.info(f"   🚀 [RUNTIME]: Initialized Agent '{self.name}'")
        logging.info(f"      -> Auto-connected to: {self.memory_db}")
        logging.info(f"      -> Auto-registered tools: {self.tools}")
        
    def run(self, user_prompt: str):
        logging.info(f"\n   🤖 [{self.name}]: Processing: '{user_prompt}'")
        
        # 1. Runtime automatically checks memory
        logging.info("      [Runtime Magic]: Retrieving context from Postgres...")
        
        # 2. Runtime automatically handles the reasoning loop
        logging.info("      [Runtime Magic]: Running internal Actor-Critic loop...")
        
        # 3. Runtime automatically formats output
        logging.info("      [Runtime Magic]: Logging trace to observability platform...")
        
        return "I have completed the task."

def run_runtime_demo():
    print("\n" + "=" * 50)
    print("🚀 AGNO / MASTRA (OPINIONATED RUNTIMES)")
    print("=" * 50)
    
    # Developer Experience (DX) is drastically simplified.
    # No while loops. No state graphs. Just a declarative object.
    agent = OpinionatedAgentRuntime(
        name="FinanceBot",
        memory_db="postgres://user:pass@localhost:5432/memory",
        tools=["get_stock_price", "calculate_rsi"]
    )
    
    result = agent.run("What is Apple's RSI today?")
    logging.info(f"\n   ✅ [FINAL]: {result}")

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("Frameworks like LangChain are libraries (you build the engine). Frameworks")
    print("like Agno (Phidata) and Mastra are Runtimes (the engine is built, you just")
    print("turn the key). Runtimes abstract away memory management, tool schemas, and")
    print("execution loops into a few lines of code, making them the fastest way to")
    print("deploy production-grade agents, at the cost of some fine-grained control.")

if __name__ == "__main__":
    print("\n=== TOPIC 14-18: AGNO AND MASTRA ===\n")
    run_runtime_demo()
