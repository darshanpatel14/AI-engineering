import logging

# --- PREREQUISITES ---
# (We simulate providing a Few-Shot example with Chain of Thought reasoning)

logging.basicConfig(level=logging.INFO, format='%(message)s')

def build_few_shot_cot_prompt(user_math_problem: str) -> str:
    """
    Builds a prompt containing a 'Few-Shot' example of 'Chain of Thought' reasoning.
    """
    
    # Notice the explicit <example> block. We are 'Showing' instead of 'Telling'.
    # We force the model to output a <reasoning> block BEFORE the <answer> block.
    
    prompt_template = f"""
    You are an expert mathematician. Solve the user's problem.
    You MUST show your work inside <reasoning> tags before providing the final <answer>.
    
    <example>
    User: If I have 3 apples and buy 2 more, but give 1 to a friend, how many do I have?
    <reasoning>
    1. Start with 3 apples.
    2. Buy 2 more: 3 + 2 = 5 apples.
    3. Give 1 away: 5 - 1 = 4 apples.
    </reasoning>
    <answer>4</answer>
    </example>
    
    User: {user_math_problem}
    """
    return prompt_template

def run_cot_demo():
    print("\n" + "=" * 50)
    print("🚀 FEW-SHOT CHAIN OF THOUGHT")
    print("=" * 50)
    
    problem = "Roger has 5 tennis balls. He buys 2 more cans of tennis balls. Each can has 3 tennis balls. How many does he have now?"
    
    logging.info("▶️ [GENERATING PROMPT]")
    prompt = build_few_shot_cot_prompt(problem)
    logging.info(prompt)
    
    logging.info("▶️ [SIMULATED LLM RESPONSE]")
    # Because we provided a Few-Shot example, the LLM will perfectly mimic the XML structure!
    simulated_output = """
    <reasoning>
    1. Roger starts with 5 balls.
    2. He buys 2 cans.
    3. Each can has 3 balls, so 2 * 3 = 6 balls.
    4. Total balls: 5 + 6 = 11 balls.
    </reasoning>
    <answer>11</answer>
    """
    logging.info(simulated_output)

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("LLMs cannot 'think' silently. Every token they generate is a unit of compute.")
    print("If you ask for an immediate answer, they will guess and hallucinate. By")
    print("providing a Few-Shot example that demands step-by-step reasoning (Chain of Thought),")
    print("you give the LLM the space to calculate the correct answer. This dramatically")
    print("increases success rates on logic and math tasks.")

if __name__ == "__main__":
    print("\n=== TOPIC 11-02: FEW SHOT CoT ===\n")
    run_cot_demo()
