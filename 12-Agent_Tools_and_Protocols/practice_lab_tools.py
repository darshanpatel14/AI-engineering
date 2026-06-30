import logging
import random
# --- PREREQUISITES ---
# 1. pip install langchain langchain-community gradio
# 2. Ollama running locally: `ollama run llama3.2:1b`

logging.basicConfig(level=logging.INFO, format='%(message)s')

# --- WORST CASE SCENARIO: THE INFINITE LANGCHAIN LOOP ---
# LangChain abstracts the tool-calling loop. But what if the LLM hallucinates an argument?
# What if it calls `get_customer_data(user_id="bob")` when `user_id` MUST be an Integer?
# The tool crashes, returns an error string to the LLM. The LLM reads the error, gets confused, 
# and tries `get_customer_data(user_id="bob")` AGAIN. 
# It will loop forever, burning thousands of dollars of API credits.
# 
# -> MITIGATION: You MUST set `max_iterations=5` when initializing the AgentExecutor.

try:
    from langchain_core.tools import tool
    from langchain_community.chat_models import ChatOllama
    from langchain.agents import AgentExecutor, create_tool_calling_agent
    from langchain_core.prompts import ChatPromptTemplate
    import gradio as gr
except ImportError:
    logging.error("Missing libraries! Please run: pip install langchain langchain-community gradio")
    exit()

# 1. Define our Custom Tool using LangChain's decorator
# LangChain will automatically parse the type hints (str) and the docstring to tell the AI how to use it!
@tool
def check_server_status(server_name: str) -> str:
    """
    Checks the current health status of a backend server. 
    Use this tool whenever the user asks if a server or website is up or down.
    """
    logging.info(f"    [SYSTEM] The AI successfully called the tool with argument: {server_name}")
    
    # JS Equivalent: const status = Math.random() > 0.5 ? 'ONLINE' : 'OFFLINE';
    status = "ONLINE" if random.random() > 0.5 else "OFFLINE"
    return f"The server '{server_name}' is currently {status}."

tools = [check_server_status]

# 2. Initialize the Local Model
# We use ChatOllama from LangChain to connect to our local Llama 3.2 instance
llm = ChatOllama(model="llama3.2:1b", temperature=0)

# Bind the tools to the LLM so it knows they exist
llm_with_tools = llm.bind_tools(tools)

# 3. Create the Prompt and Agent
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are an intelligent DevOps assistant. You have access to tools. Use them if needed."),
    ("human", "{input}"),
    ("placeholder", "{agent_scratchpad}"), # Required by LangChain to track tool execution history
])

agent = create_tool_calling_agent(llm, tools, prompt)

# Mitigation: max_iterations=3 prevents the infinite loop worst-case scenario!
agent_executor = AgentExecutor(agent=agent, tools=tools, verbose=True, max_iterations=3)

# 4. Define the Gradio Chatbot Interface function
def chatbot_interface(user_message: str, history: list) -> str:
    """
    This function is called every time the user hits "Send" in the Gradio web UI.
    It passes the message to the LangChain Agent.
    """
    try:
        logging.info(f"\nUser hit send in UI: '{user_message}'")
        
        # JS Equivalent: const response = await agentExecutor.invoke({input: userMessage});
        response = agent_executor.invoke({"input": user_message})
        
        return response["output"]
    except Exception as e:
        logging.error(f"Agent Execution Failed: {e}")
        return "I'm sorry, I encountered an internal backend error while trying to process that."

def launch_ui():
    """Launches the Web UI."""
    logging.info("Starting Gradio Web Server on http://127.0.0.1:7860 ...")
    
    # Create a beautiful web UI in one line of code
    demo = gr.ChatInterface(
        fn=chatbot_interface,
        title="🤖 DevOps Agent (LangChain + Gradio)",
        description="Ask me to check the status of a server! I will use my custom Python tool to find out.",
        theme="soft"
    )
    
    # Launch the server!
    demo.launch(server_name="127.0.0.1", server_port=7860)


if __name__ == "__main__":
    logging.info("=== CHAPTER 12: LANGCHAIN & GRADIO LAB ===")
    logging.info("Please open http://127.0.0.1:7860 in your web browser.")
    launch_ui()
