import logging
from typing import TypedDict

# --- PREREQUISITES ---
# pip install langchain langchain-community langgraph
# Ollama running locally: `ollama run llama3.2:1b`

logging.basicConfig(level=logging.INFO, format='%(message)s')

try:
    from langchain_community.chat_models import ChatOllama
    from langchain_core.prompts import ChatPromptTemplate
    from langgraph.graph import StateGraph, END
except ImportError:
    logging.error("Missing libraries! Run: pip install langchain langchain-community langgraph")
    exit()

# ==========================================
# ENTERPRISE COMPONENT 1: THE STATE
# ==========================================
# This defines the exact shape of the shared memory passed between the 3 Agents.
class TeamState(TypedDict):
    user_request: str
    spec: str
    code: str
    qa_feedback: str
    revision_count: int
    is_approved: bool

# Initialize the global LLM used by all agents
llm = ChatOllama(model="llama3.2:1b", temperature=0.2)

# ==========================================
# ENTERPRISE COMPONENT 2: THE AGENT NODES
# ==========================================
def product_manager_node(state: TeamState) -> TeamState:
    """Agent 1: Writes the Technical Spec."""
    logging.info("👔 [MANAGER] Writing technical specification...")
    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are a Technical Product Manager. Convert the user's idea into a strict 3-point technical spec."),
        ("human", "{user_request}")
    ])
    chain = prompt | llm
    result = chain.invoke({"user_request": state["user_request"]})
    return {"spec": result.content} # Updates the state

def developer_node(state: TeamState) -> TeamState:
    """Agent 2: Writes the Code."""
    logging.info(f"💻 [DEVELOPER] Writing code (Revision {state['revision_count']})...")
    
    # If there is QA feedback, the developer must fix it.
    if state.get("qa_feedback"):
        human_prompt = "Spec:\n{spec}\n\nPrevious Code:\n{code}\n\nQA Feedback to fix:\n{qa_feedback}"
    else:
        human_prompt = "Spec:\n{spec}\n\nPlease write the code."
        
    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are a Senior Developer. Write python code to fulfill the spec. ONLY output code, no explanations."),
        ("human", human_prompt)
    ])
    chain = prompt | llm
    result = chain.invoke({
        "spec": state["spec"], 
        "code": state.get("code", ""),
        "qa_feedback": state.get("qa_feedback", "")
    })
    
    # Update State: increment revision counter to prevent infinite loops!
    return {"code": result.content, "revision_count": state["revision_count"] + 1}

def qa_engineer_node(state: TeamState) -> TeamState:
    """Agent 3: Reviews the Code."""
    logging.info("🔬 [QA] Reviewing the code...")
    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are a strict QA Engineer. Does this code fulfill the spec? If yes, output 'APPROVED'. If no, explain what is wrong."),
        ("human", "Spec:\n{spec}\n\nCode:\n{code}")
    ])
    chain = prompt | llm
    result = chain.invoke({"spec": state["spec"], "code": state["code"]})
    
    feedback = result.content.strip()
    if "APPROVED" in feedback.upper():
        logging.info("✅ [QA] Code Approved!")
        return {"is_approved": True, "qa_feedback": "APPROVED"}
    else:
        logging.warning(f"❌ [QA] Code Rejected! Feedback: {feedback[:100]}...")
        return {"is_approved": False, "qa_feedback": feedback}

# ==========================================
# ENTERPRISE COMPONENT 3: THE ROUTER
# ==========================================
def should_continue(state: TeamState) -> str:
    """
    This is the Conditional Edge. It decides where the graph goes after QA.
    """
    if state["is_approved"]:
        return "end" # QA passed, we are done.
        
    # [WORST CASE MITIGATION]: The Death Spiral cut-off.
    if state["revision_count"] >= 3:
        logging.error("💀 [SYSTEM] Maximum revisions reached. Halting Swarm to save API credits.")
        return "end"
        
    return "developer" # QA failed, send it back to the developer

# ==========================================
# ENTERPRISE COMPONENT 4: THE LANGGRAPH
# ==========================================
def build_and_run_swarm():
    workflow = StateGraph(TeamState)
    
    # 1. Add Nodes
    workflow.add_node("manager", product_manager_node)
    workflow.add_node("developer", developer_node)
    workflow.add_node("qa", qa_engineer_node)
    
    # 2. Add Edges (The standard flow)
    workflow.set_entry_point("manager")
    workflow.add_edge("manager", "developer")
    workflow.add_edge("developer", "qa")
    
    # 3. Add Conditional Edges (The loop)
    workflow.add_conditional_edges(
        "qa",
        should_continue,
        {
            "end": END,
            "developer": "developer" # Loop back!
        }
    )
    
    # Compile the graph
    app = workflow.compile()
    
    print("\n=== PROJECT 10: MULTI-AGENT SOFTWARE TEAM ===\n")
    
    # Initial State
    initial_state = {
        "user_request": "Write a python function to calculate the Fibonacci sequence.",
        "spec": "",
        "code": "",
        "qa_feedback": "",
        "revision_count": 0,
        "is_approved": False
    }
    
    # Run the swarm!
    final_state = app.invoke(initial_state)
    
    print("\n" + "="*50)
    print("🚀 FINAL SWARM OUTPUT")
    print("="*50)
    print(final_state["code"])

if __name__ == "__main__":
    build_and_run_swarm()
