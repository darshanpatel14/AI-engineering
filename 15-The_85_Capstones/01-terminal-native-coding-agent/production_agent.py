import logging
import os
import subprocess
import psycopg2

# --- PREREQUISITES ---
# pip install langchain langchain-community langchain-postgres psycopg2-binary
# Ensure PostgreSQL is running on port 5432.

logging.basicConfig(level=logging.INFO, format='%(message)s')

try:
    from langchain_core.tools import tool
    from langchain_community.chat_models import ChatOllama
    from langchain.agents import AgentExecutor, create_tool_calling_agent
    from langchain_core.prompts import ChatPromptTemplate
    from langchain_postgres import PostgresChatMessageHistory
    from langchain_core.runnables.history import RunnableWithMessageHistory
except ImportError:
    logging.error("Missing libraries! Run: pip install langchain langchain-community langchain-postgres psycopg2-binary")
    exit()

# ==========================================
# ENTERPRISE COMPONENT 1: THE TOOLS
# ==========================================
# In LangChain, the @tool decorator reads the docstring and type hints to generate 
# a strict JSON Schema. This tells the LLM exactly what arguments it is allowed to pass.

@tool
def write_python_file(filename: str, code: str) -> str:
    """
    Writes Python code to a file on the local hard drive.
    Always use this tool BEFORE trying to execute code.
    """
    # [WORST CASE SCENARIO MITIGATION]: Directory Traversal Attack
    # What if the AI hallucinates and tries to write to "../../etc/passwd"?
    # Production code MUST sanitize the filename.
    safe_filename = os.path.basename(filename) 
    
    with open(safe_filename, "w") as f:
        f.write(code)
    return f"Successfully wrote code to {safe_filename}."

@tool
def execute_python_file(filename: str) -> str:
    """
    Executes a python file and returns the terminal output or the error traceback.
    Use this to test the code you just wrote.
    """
    safe_filename = os.path.basename(filename)
    if not os.path.exists(safe_filename):
        return f"Error: {safe_filename} does not exist."
    
    logging.info(f"    [SECURITY WARNING] The Agent is executing: python {safe_filename}")
    
    # Run the command and capture the output (stdout and stderr)
    try:
        # timeout=10 prevents the AI from writing an infinite while loop and freezing our server!
        result = subprocess.run(
            ["python", safe_filename], 
            capture_output=True, 
            text=True, 
            timeout=10
        )
        if result.returncode == 0:
            return f"Execution Successful. Output:\n{result.stdout}"
        else:
            return f"Execution Failed. Traceback:\n{result.stderr}"
    except subprocess.TimeoutExpired:
        return "Error: Execution timed out. Did you write an infinite loop?"

tools = [write_python_file, execute_python_file]

# ==========================================
# ENTERPRISE COMPONENT 2: THE DB MEMORY
# ==========================================
DB_CONNECTION = "postgresql://postgres:mysecretpassword@localhost:5432/postgres"

def get_session_history(session_id: str):
    """Connects to Postgres to permanently log every action the Agent takes."""
    PostgresChatMessageHistory.create_tables(DB_CONNECTION, "agent_logs")
    return PostgresChatMessageHistory(
        table_name="agent_logs",
        session_id=session_id,
        connection_string=DB_CONNECTION,
    )

# ==========================================
# ENTERPRISE COMPONENT 3: THE AGENT LOOP
# ==========================================
def launch_terminal_agent():
    """Builds and runs the ReAct Coding Agent."""
    
    # 1. Initialize Local LLM
    llm = ChatOllama(model="llama3.2:1b", temperature=0)
    
    # 2. System Prompt
    system_prompt = (
        "You are an autonomous Terminal-Native Coding Agent. "
        "Your job is to write python scripts, save them to disk, and execute them to test them. "
        "If you encounter an error during execution, you must rewrite the code and try again until it succeeds."
    )
    prompt = ChatPromptTemplate.from_messages([
        ("system", system_prompt),
        ("placeholder", "{history}"), # Injects the Postgres DB History here
        ("human", "{input}"),
        ("placeholder", "{agent_scratchpad}"), # Injects the ReAct tool-calling thought process here
    ])
    
    # 3. Create the LangChain Agent
    agent = create_tool_calling_agent(llm, tools, prompt)
    
    # [WORST CASE SCENARIO MITIGATION]: The Infinite Debug Loop
    # We set max_iterations=5 so the AI gives up if it can't fix the bug after 5 tries,
    # rather than bankrupting our API account.
    agent_executor = AgentExecutor(agent=agent, tools=tools, verbose=True, max_iterations=5)
    
    # 4. Wrap with DB Memory
    agent_with_history = RunnableWithMessageHistory(
        agent_executor,
        get_session_history,
        input_messages_key="input",
        history_messages_key="history",
    )
    
    print("\n" + "="*50)
    print("🤖 TERMINAL-NATIVE CODING AGENT ONLINE")
    print("="*50)
    print("(Type 'exit' to quit)\n")
    
    session_id = "terminal_agent_session_01" # In a real app, this would be a UUID per user
    
    while True:
        user_input = input("User >> ")
        if user_input.lower() in ['quit', 'exit']:
            break
            
        print("\nAgent is thinking... (Check terminal logs for tool execution)\n")
        response = agent_with_history.invoke(
            {"input": user_input},
            config={"configurable": {"session_id": session_id}}
        )
        print(f"\nAgent >> {response['output']}\n")

if __name__ == "__main__":
    launch_terminal_agent()
