import logging

# --- PREREQUISITES ---
# pip install langchain langchain-community
# Ollama running locally: `ollama run llama3.2:1b` (Must support tools!)

logging.basicConfig(level=logging.INFO, format='%(message)s')

try:
    from langchain_community.chat_models import ChatOllama
    from langchain_core.tools import tool
except ImportError:
    logging.error("Missing libraries! Run: pip install langchain langchain-community")
    exit()

# ==========================================
# ENTERPRISE COMPONENT 1: DEFINE THE TOOL
# ==========================================
# The `@tool` decorator automatically parses the docstring and type hints!
# The docstring is literally the prompt the LLM reads to understand what the tool does.
@tool
def calculate_compound_interest(principal: float, rate: float, years: int) -> float:
    """Calculates compound interest over a given number of years."""
    logging.info(f"   [SYSTEM EXECUTING TOOL] -> calculate_compound_interest(P={principal}, R={rate}, Y={years})")
    
    # Formula: A = P(1 + r)^t
    amount = principal * (1 + rate)**years
    return round(amount, 2)

def run_function_calling_demo():
    """Demonstrates binding a Python function to an LLM."""
    
    # ==========================================
    # ENTERPRISE COMPONENT 2: BIND TOOLS TO LLM
    # ==========================================
    logging.info("🧠 Initializing LLM and binding tools...")
    llm = ChatOllama(model="llama3.2:1b", temperature=0)
    
    # This sends the JSON Schema of the tool to the LLM
    llm_with_tools = llm.bind_tools([calculate_compound_interest])
    
    user_query = "If I invest $1000 at a 5% interest rate, how much will I have in 10 years?"
    logging.info(f"\n🗣️ [USER]: {user_query}")
    
    # ==========================================
    # ENTERPRISE COMPONENT 3: INVOCATION
    # ==========================================
    logging.info("⏳ Waiting for LLM to decide what to do...")
    response = llm_with_tools.invoke(user_query)
    
    print("\n" + "=" * 50)
    print("🤖 LLM DECISION:")
    print("=" * 50)
    
    # Check if the LLM decided to call a tool!
    if response.tool_calls:
        print(f"The LLM halted generation and requested a tool call!")
        for tool_call in response.tool_calls:
            print(f"Tool Name: {tool_call['name']}")
            print(f"Arguments: {tool_call['args']}")
            
            # [WORST CASE MITIGATION]: In a real Agent loop (like LangGraph), 
            # we would execute the tool here inside a Try/Catch, and pass the 
            # result BACK to the LLM to formulate the final sentence.
            
            # For the lab, we just execute it manually to prove it works.
            if tool_call['name'] == 'calculate_compound_interest':
                result = calculate_compound_interest.invoke(tool_call['args'])
                print(f"\n✅ Final Math Result: ${result}")
    else:
        print("The LLM decided to answer with plain text:")
        print(response.content)

if __name__ == "__main__":
    print("\n=== TOPIC 09: FUNCTION CALLING (TOOLS) ===\n")
    run_function_calling_demo()
