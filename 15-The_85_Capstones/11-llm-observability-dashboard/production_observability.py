import logging
import os

# --- PREREQUISITES ---
# pip install langchain langchain-community arize-phoenix openinference-instrumentation-langchain
# Ollama running locally: `ollama run llama3.2:1b`

logging.basicConfig(level=logging.INFO, format='%(message)s')

try:
    from langchain_community.chat_models import ChatOllama
    from langchain_core.prompts import ChatPromptTemplate
    from langchain.agents import AgentExecutor, create_tool_calling_agent
    from langchain_core.tools import tool
    import phoenix as px
    from openinference.instrumentation.langchain import LangChainInstrumentor
except ImportError:
    logging.error("Missing libraries! Run: pip install langchain arize-phoenix openinference-instrumentation-langchain")
    exit()

# ==========================================
# ENTERPRISE COMPONENT 1: START THE TRACER
# ==========================================
def initialize_observability():
    """
    Starts the local Arize Phoenix dashboard and hooks into LangChain.
    Any LangChain call made after this will be automatically tracked!
    """
    logging.info("📊 [OBSERVABILITY] Starting local Phoenix Dashboard...")
    
    # Start the local web server
    session = px.launch_app()
    logging.info(f"✅ Dashboard is live at: {session.url}")
    
    # MAGIC: This one line instruments all LangChain components automatically.
    # It wraps LLMs, Tools, and Chains with OpenTelemetry spans.
    LangChainInstrumentor().instrument()
    
    return session

# ==========================================
# ENTERPRISE COMPONENT 2: THE MOCK TOOLS
# ==========================================
@tool
def calculate_shipping(weight: float) -> str:
    """Calculates shipping cost based on weight in kg."""
    # We will be able to see exactly how long this function took in the dashboard!
    cost = weight * 5.50
    return f"Shipping cost is ${cost:.2f}"

@tool
def check_inventory(item_name: str) -> str:
    """Checks if an item is in stock."""
    return f"Yes, {item_name} is in stock."

tools = [calculate_shipping, check_inventory]

# ==========================================
# ENTERPRISE COMPONENT 3: RUN THE AGENT
# ==========================================
def run_traced_agent():
    llm = ChatOllama(model="llama3.2:1b", temperature=0)
    
    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are an e-commerce assistant. Use your tools to help the user."),
        ("human", "{input}"),
        ("placeholder", "{agent_scratchpad}"),
    ])
    
    agent = create_tool_calling_agent(llm, tools, prompt)
    agent_executor = AgentExecutor(agent=agent, tools=tools, verbose=True)
    
    user_query = "Do you have the 'SuperWidget' in stock? If so, how much does it cost to ship it? It weighs 2.5 kg."
    logging.info(f"\n🗣️ [USER]: {user_query}")
    
    try:
        response = agent_executor.invoke({"input": user_query})
        print("\n" + "="*50)
        print("🤖 [BOT]:", response["output"])
        print("="*50)
    except Exception as e:
        logging.error(f"Agent failed: {e}")

if __name__ == "__main__":
    print("\n=== PROJECT 11: LLM OBSERVABILITY DASHBOARD ===\n")
    
    dashboard_session = initialize_observability()
    
    # Run the agent. All actions will be traced and sent to the dashboard.
    run_traced_agent()
    
    print("\n" + "-"*50)
    print(f"👀 IMPORTANT: Open your browser to {dashboard_session.url} to see the Traces!")
    print("-"*50)
    
    # Keep the script alive so the user can view the dashboard
    input("Press Enter to shutdown the observability server...")
