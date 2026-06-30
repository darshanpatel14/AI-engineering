import logging

# --- PREREQUISITES ---
# pip install langchain langchain-community
# Ollama running locally: `ollama run llama3.2:1b`

logging.basicConfig(level=logging.INFO, format='%(message)s')

try:
    from langchain_community.chat_models import ChatOllama
    from langchain_core.prompts import ChatPromptTemplate
except ImportError:
    logging.error("Missing libraries! Run: pip install langchain langchain-community")
    exit()

def run_prompt_engineering_demo():
    """Demonstrates production-grade Prompt Engineering."""
    logging.info("🧠 Initializing LLM...")
    # Temperature 0.2: Slightly creative but mostly deterministic
    llm = ChatOllama(model="llama3.2:1b", temperature=0.2)
    
    # ==========================================
    # ENTERPRISE COMPONENT: ChatPromptTemplate
    # ==========================================
    # We strictly separate the System instructions from the Human input.
    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are a Senior Technical Writer. You explain complex technical concepts to a {target_audience}. Keep your explanation under 3 sentences."),
        ("human", "Explain: {concept}")
    ])
    
    # Combine the prompt and the LLM into a Chain
    chain = prompt | llm
    
    # --- Scenario 1: Explaining to a 5 year old ---
    logging.info("\n🗣️ [SCENARIO 1: Audience = 5 Year Old]")
    response_1 = chain.invoke({
        "target_audience": "5 year old child",
        "concept": "Quantum Computing"
    })
    print("-" * 40)
    print(response_1.content)
    
    # --- Scenario 2: Explaining to a PhD ---
    logging.info("\n🗣️ [SCENARIO 2: Audience = PhD Physicist]")
    response_2 = chain.invoke({
        "target_audience": "PhD Physicist",
        "concept": "Quantum Computing"
    })
    print("-" * 40)
    print(response_2.content)

if __name__ == "__main__":
    print("\n=== TOPIC 01: PROMPT ENGINEERING ===\n")
    run_prompt_engineering_demo()
