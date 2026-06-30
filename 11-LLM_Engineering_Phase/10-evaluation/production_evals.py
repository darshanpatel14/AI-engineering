import logging
import json

# --- PREREQUISITES ---
# (We simulate using a Judge LLM to evaluate the output of an App LLM)

logging.basicConfig(level=logging.INFO, format='%(message)s')

def simulate_llm_judge(question: str, context: str, app_answer: str) -> dict:
    """
    Simulates sending the App's answer to GPT-4 to be evaluated.
    """
    logging.info("   ⚖️ [JUDGE LLM]: Evaluating faithfulness to the context...")
    
    # We ask the Judge to check if the app hallucinated.
    # The App said the password is '123', but the context said 'Password!'.
    if "123" in app_answer and "123" not in context:
        # The Judge catches the hallucination!
        # It outputs structured JSON.
        mock_judge_output = {
            "reasoning": "The application stated the password is '123', but the provided context states the password is 'Password!'. This is a hallucination.",
            "pass": False
        }
    else:
        mock_judge_output = {
            "reasoning": "The application correctly extracted the password from the context.",
            "pass": True
        }
        
    return mock_judge_output

def run_evaluation_demo():
    print("\n" + "=" * 50)
    print("🚀 LLM-AS-A-JUDGE (UNIT TESTING AI)")
    print("=" * 50)
    
    # The data in our application
    user_q = "What is the Wi-Fi password?"
    db_context = "The Wi-Fi password is 'Password!'."
    
    logging.info("▶️ [SCENARIO A: THE APP HALLUCINATES]")
    bad_app_answer = "The Wi-Fi password is '123'."
    
    logging.info(f"   App Output: '{bad_app_answer}'")
    
    # We run our Unit Test (The LLM Judge)
    eval_result = simulate_llm_judge(user_q, db_context, bad_app_answer)
    
    if not eval_result["pass"]: # JS: `if (!eval_result.pass)`
        logging.error(f"   ❌ TEST FAILED: {eval_result['reasoning']}\n")
        
    logging.info("▶️ [SCENARIO B: THE APP IS FACTUAL]")
    good_app_answer = "The Wi-Fi password is 'Password!'."
    
    logging.info(f"   App Output: '{good_app_answer}'")
    eval_result = simulate_llm_judge(user_q, db_context, good_app_answer)
    
    if eval_result["pass"]:
        logging.info(f"   ✅ TEST PASSED: {eval_result['reasoning']}")

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("You cannot use strict string matching (Regex) to unit test AI apps.")
    print("Instead, you build CI/CD pipelines where a smarter model (GPT-4) acts")
    print("as a Judge. You feed it the question, the database context, and the")
    print("AI's answer. If the AI made up facts, the Judge catches it, outputs")
    print("a failure flag, and breaks the build just like a standard Unit Test.")

if __name__ == "__main__":
    print("\n=== TOPIC 11-10: LLM-AS-A-JUDGE ===\n")
    run_evaluation_demo()
