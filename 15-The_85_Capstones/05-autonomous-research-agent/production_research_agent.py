import logging
import json

# --- PREREQUISITES ---
# pip install langchain langchain-community duckduckgo-search
# Ollama running locally: `ollama run llama3.2:1b`

logging.basicConfig(level=logging.INFO, format='%(message)s')

try:
    from langchain_community.tools import DuckDuckGoSearchRun
    from langchain_community.chat_models import ChatOllama
    from langchain_core.prompts import ChatPromptTemplate
    from langchain.agents import AgentExecutor, create_tool_calling_agent
except ImportError:
    logging.error("Missing libraries! Run: pip install langchain langchain-community duckduckgo-search")
    exit()

# ==========================================
# ENTERPRISE COMPONENT 1: THE INTERNET TOOL
# ==========================================
# We give the AI a direct pipeline to the DuckDuckGo search engine.
search_tool = DuckDuckGoSearchRun()
tools = [search_tool]

# ==========================================
# ENTERPRISE COMPONENT 2: THE PLANNER
# ==========================================
def generate_research_plan(topic: str) -> list:
    """The Planner LLM breaks the massive topic into 3 actionable search steps."""
    logging.info(f"🧠 [PLANNER] Generating research roadmap for: '{topic}'")
    
    llm = ChatOllama(model="llama3.2:1b", temperature=0)
    
    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are a Chief Researcher. Break the user's topic into exactly 3 search queries. Output ONLY a JSON list of strings. Do not explain."),
        ("human", "{topic}")
    ])
    
    chain = prompt | llm
    response = chain.invoke({"topic": topic})
    
    try:
        # Parse the LLM's JSON output
        plan = json.loads(response.content)
        logging.info(f"📋 [PLANNER] Roadmap created: {plan}")
        return plan
    except Exception as e:
        # [WORST CASE MITIGATION]: If the LLM hallucinates markdown instead of pure JSON,
        # we fallback to a hardcoded generic search so the pipeline doesn't crash.
        logging.warning("Planner failed to output valid JSON. Falling back to generic plan.")
        return [f"Latest news about {topic}"]

# ==========================================
# ENTERPRISE COMPONENT 3: THE EXECUTOR
# ==========================================
def execute_research(plan: list) -> str:
    """The Executor Agent takes the plan and uses the Search Tool to gather data."""
    llm = ChatOllama(model="llama3.2:1b", temperature=0)
    llm_with_tools = llm.bind_tools(tools)
    
    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are a Research Executor. You MUST use the DuckDuckGo tool to search the internet and summarize the findings."),
        ("human", "{input}"),
        ("placeholder", "{agent_scratchpad}"),
    ])
    
    agent = create_tool_calling_agent(llm_with_tools, tools, prompt)
    
    # max_iterations=3 prevents the "Infinite Rabbit Hole" worst-case scenario!
    agent_executor = AgentExecutor(agent=agent, tools=tools, verbose=False, max_iterations=3)
    
    compiled_research = ""
    
    for step_num, step_query in enumerate(plan):
        logging.info(f"\n🕵️‍♂️ [EXECUTOR] Executing Step {step_num + 1}: Searching for '{step_query}'...")
        try:
            result = agent_executor.invoke({"input": f"Search the internet for: {step_query}"})
            compiled_research += f"\n### Research on {step_query}:\n{result['output']}\n"
        except Exception as e:
            logging.error(f"Execution failed for step {step_num}: {e}")
            
    return compiled_research

if __name__ == "__main__":
    print("\n=== PROJECT 05: AUTONOMOUS RESEARCH AGENT ===\n")
    
    user_topic = "Current developments in Solid State Batteries for EVs"
    
    # 1. Plan
    roadmap = generate_research_plan(user_topic)
    
    # 2. Execute
    raw_data = execute_research(roadmap)
    
    # 3. Synthesize (In a full system, a final LLM call would rewrite `raw_data` into a beautiful essay)
    print("\n" + "="*50)
    print("📚 FINAL RESEARCH DOSSIER")
    print("="*50)
    print(raw_data)
