import logging
from typing import Literal

# --- PREREQUISITES ---
# pip install langchain langchain-community pydantic
# Ollama running locally: `ollama run llama3.2:1b`

logging.basicConfig(level=logging.INFO, format='%(message)s')

try:
    from langchain_community.chat_models import ChatOllama
    from langchain_core.prompts import ChatPromptTemplate
    from pydantic import BaseModel, Field
except ImportError:
    logging.error("Missing libraries! Run: pip install langchain langchain-community pydantic")
    exit()

# ==========================================
# ENTERPRISE COMPONENT 1: THE EVALUATION SCHEMA
# ==========================================
# We force the Judge to output a strict JSON grade.
class EvaluationScore(BaseModel):
    reasoning: str = Field(description="Step-by-step logic justifying the grade.")
    score: Literal[1, 2, 3, 4, 5] = Field(description="1 is completely wrong/hallucinated, 5 is perfect match.")

def run_evaluation_demo():
    """Demonstrates LLM-as-a-Judge for automated testing."""
    
    # In production, the Judge MUST be a powerful model (e.g., GPT-4).
    # For this lab, we use local Llama, with temperature=0 for strict grading.
    judge_llm = ChatOllama(model="llama3.2:1b", temperature=0)
    structured_judge = judge_llm.with_structured_output(EvaluationScore)
    
    # ==========================================
    # ENTERPRISE COMPONENT 2: THE JUDGE PROMPT
    # ==========================================
    judge_prompt = ChatPromptTemplate.from_messages([
        ("system", "You are an impartial AI Judge. Compare the AI Answer against the Ground Truth. "
                   "Ignore stylistic differences. Focus purely on factual accuracy."),
        ("human", "Question: {question}\n\nGround Truth: {ground_truth}\n\nAI Answer: {ai_answer}")
    ])
    
    eval_chain = judge_prompt | structured_judge
    
    # --- TEST SUITE ---
    question = "Who is the CEO of Acme Corp and what was the Q3 revenue?"
    ground_truth = "Jane Doe is the CEO. Q3 revenue was $2.5 million."
    
    logging.info("🧪 [RUNNING UNIT TESTS FOR LLM]")
    
    # Test 1: A perfect semantic match (but completely different string)
    good_answer = "Acme Corp brought in 2.5m in the third quarter under the leadership of CEO Jane Doe."
    
    logging.info("\n▶️ [TEST 1]: Evaluating semantically correct answer...")
    logging.info(f"   Answer: {good_answer}")
    
    try:
        result_1: EvaluationScore = eval_chain.invoke({
            "question": question,
            "ground_truth": ground_truth,
            "ai_answer": good_answer
        })
        print(f"   [JUDGE SCORE]: {result_1.score}/5")
        print(f"   [REASONING]: {result_1.reasoning}")
    except Exception as e:
        logging.error(f"Failed to grade: {e}")
        
    # Test 2: A hallucinated match
    bad_answer = "John Smith is the CEO and revenue was 5 billion dollars."
    
    logging.info("\n▶️ [TEST 2]: Evaluating hallucinated answer...")
    logging.info(f"   Answer: {bad_answer}")
    
    try:
        result_2: EvaluationScore = eval_chain.invoke({
            "question": question,
            "ground_truth": ground_truth,
            "ai_answer": bad_answer
        })
        print(f"   [JUDGE SCORE]: {result_2.score}/5")
        print(f"   [REASONING]: {result_2.reasoning}")
    except Exception as e:
        logging.error(f"Failed to grade: {e}")

if __name__ == "__main__":
    print("\n=== TOPIC 10: EVALUATION (LLM-AS-A-JUDGE) ===\n")
    run_evaluation_demo()
