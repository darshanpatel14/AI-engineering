import logging
import random

# --- PREREQUISITES ---
# pip install langchain langchain-community
# Ollama running locally: `ollama run llama3.2:1b`

logging.basicConfig(level=logging.INFO, format='%(message)s')

try:
    from langchain_core.tools import tool
    from langchain_community.chat_models import ChatOllama
    from langchain.agents import AgentExecutor, create_tool_calling_agent
    from langchain_core.prompts import ChatPromptTemplate
except ImportError:
    logging.error("Missing libraries! Run: pip install langchain langchain-community")
    exit()

# ==========================================
# ENTERPRISE COMPONENT 1: READ-ONLY INFRA TOOLS
# ==========================================
# In production, these tools would execute `kubectl` or hit the Datadog API.
# Here we mock them, but the architectural pattern remains identical.

@tool
def get_pod_status(namespace: str) -> str:
    """
    Retrieves the health status of all pods in a given Kubernetes namespace.
    Use this to identify which service is failing.
    """
    logging.info(f"    [TOOL EXECUTED] fetching pod status for namespace: {namespace}")
    # Mocking a failing 'payment-service' pod
    return "auth-service: Running (100%)\nuser-service: Running (100%)\npayment-service: CrashLoopBackOff (Failing)"

@tool
def fetch_recent_logs(service_name: str, lines: int = 50) -> str:
    """
    Fetches the most recent logs for a specific service.
    CRITICAL: Keep 'lines' small (under 100) to avoid flooding the context window.
    """
    logging.info(f"    [TOOL EXECUTED] fetching {lines} lines of logs for {service_name}")
    
    if service_name == "payment-service":
        return """
        [INFO] Payment attempt initiated for user 992.
        [INFO] Connecting to Stripe API...
        [ERROR] FATAL: ConnectionRefusedError. Stripe API key is expired or invalid.
        [INFO] Retrying...
        [ERROR] FATAL: ConnectionRefusedError.
        """
    return f"[INFO] {service_name} is operating normally. No errors found."

# [WORST CASE MITIGATION]: Notice that there is NO `restart_pod` tool.
# The agent is strictly Read-Only.

tools = [get_pod_status, fetch_recent_logs]

# ==========================================
# ENTERPRISE COMPONENT 2: THE SRE AGENT
# ==========================================
def run_devops_agent(incident_report: str):
    """Initializes the DevOps agent to troubleshoot an incident."""
    logging.info(f"🚨 [PAGERDUTY ALERT]: {incident_report}\n")
    
    llm = ChatOllama(model="llama3.2:1b", temperature=0) # Temp 0: We want factual log analysis, not creative guessing.
    
    system_prompt = (
        "You are an elite Site Reliability Engineer (SRE). "
        "Your job is to troubleshoot production outages. "
        "Step 1: Check the status of the pods. "
        "Step 2: Fetch the logs of the failing pod. "
        "Step 3: Output a concise Root Cause Analysis (RCA) explaining EXACTLY why it crashed."
    )
    
    prompt = ChatPromptTemplate.from_messages([
        ("system", system_prompt),
        ("human", "{input}"),
        ("placeholder", "{agent_scratchpad}"),
    ])
    
    agent = create_tool_calling_agent(llm, tools, prompt)
    agent_executor = AgentExecutor(agent=agent, tools=tools, verbose=False, max_iterations=4)
    
    logging.info("🤖 [AGENT] Investigating infrastructure...")
    try:
        response = agent_executor.invoke({"input": incident_report})
        
        print("\n" + "="*50)
        print("📋 ROOT CAUSE ANALYSIS (RCA)")
        print("="*50)
        print(response["output"])
    except Exception as e:
        logging.error(f"Agent failed to complete investigation: {e}")

if __name__ == "__main__":
    print("\n=== PROJECT 06: DEVOPS TROUBLESHOOTING AGENT ===\n")
    
    user_issue = "Customers are complaining that they cannot checkout their shopping carts in the 'production' namespace."
    run_devops_agent(user_issue)
