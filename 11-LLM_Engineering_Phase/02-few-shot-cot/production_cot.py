import logging

# --- PREREQUISITES ---
# pip install langchain langchain-community
# Ollama running locally: `ollama run llama3.2:1b`

logging.basicConfig(level=logging.INFO, format='%(message)s')

try:
    from langchain_community.chat_models import ChatOllama
    from langchain_core.prompts import (
        ChatPromptTemplate,
        FewShotChatMessagePromptTemplate,
    )
except ImportError:
    logging.error("Missing libraries! Run: pip install langchain langchain-community")
    exit()

def run_few_shot_cot():
    """Demonstrates Few-Shot Chain of Thought Prompting."""
    llm = ChatOllama(model="llama3.2:1b", temperature=0) # Temp 0 for strict math/logic
    
    # ==========================================
    # ENTERPRISE COMPONENT 1: THE EXAMPLES
    # ==========================================
    # We provide exactly how we want the model to "think".
    examples = [
        {
            "input": "If John has 5 apples and eats 2, then buys 3 more, how many does he have?",
            "output": "Thinking Process:\n1. John starts with 5 apples.\n2. He eats 2, leaving 5 - 2 = 3.\n3. He buys 3 more, resulting in 3 + 3 = 6.\nFINAL ANSWER: 6"
        },
        {
            "input": "A train travels 60 mph for 2 hours, then 30 mph for 1 hour. Total distance?",
            "output": "Thinking Process:\n1. First leg: 60 miles/hour * 2 hours = 120 miles.\n2. Second leg: 30 miles/hour * 1 hour = 30 miles.\n3. Total distance = 120 + 30 = 150 miles.\nFINAL ANSWER: 150"
        }
    ]
    
    # ==========================================
    # ENTERPRISE COMPONENT 2: THE FEW-SHOT TEMPLATE
    # ==========================================
    # This template formats how EACH example is injected into the context window.
    example_prompt = ChatPromptTemplate.from_messages([
        ("human", "{input}"),
        ("ai", "{output}"),
    ])
    
    few_shot_prompt = FewShotChatMessagePromptTemplate(
        example_prompt=example_prompt,
        examples=examples,
    )
    
    # ==========================================
    # ENTERPRISE COMPONENT 3: THE FINAL PROMPT
    # ==========================================
    # We combine the System Instructions, the Few-Shot Examples, and the actual User Input.
    final_prompt = ChatPromptTemplate.from_messages([
        ("system", "You are a logical math assistant. You MUST break down your reasoning in a 'Thinking Process' before providing the 'FINAL ANSWER'."),
        few_shot_prompt,
        ("human", "{user_input}"),
    ])
    
    chain = final_prompt | llm
    
    # Run the Chain
    user_question = "Sarah reads 10 pages a day. After 4 days, she reads 20 pages on the 5th day. How many pages total?"
    logging.info(f"🗣️ [USER]: {user_question}")
    
    logging.info("🧠 [BOT] Calculating using Chain of Thought...")
    response = chain.invoke({"user_input": user_question})
    
    print("\n" + "-" * 40)
    print(response.content)
    print("-" * 40)

if __name__ == "__main__":
    print("\n=== TOPIC 02: FEW-SHOT CHAIN OF THOUGHT ===\n")
    run_few_shot_cot()
