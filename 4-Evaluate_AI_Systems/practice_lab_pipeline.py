import logging
import requests
import time
import re
from typing import Tuple

# Ensure Ollama is running: `ollama run llama3.2:1b`
OLLAMA_API_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "llama3.2:1b"

# JS equivalent: console.log setup
logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')

def query_local_ollama_with_latency(prompt: str) -> Tuple[str, float]:
    """
    Sends a query and measures total latency (a crucial evaluation metric).
    """
    # JS equivalent: const payload = { ... }
    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False,
        "options": {
            "temperature": 0.0 # Deterministic for evaluation
        }
    }
    
    # JS equivalent: const startTime = performance.now();
    start_time = time.time() 
    
    try:
        response = requests.post(OLLAMA_API_URL, json=payload, timeout=30.0)
        response.raise_for_status() 
        
        # JS equivalent: const latency = (performance.now() - startTime) / 1000;
        end_time = time.time()
        latency = end_time - start_time
        
        return response.json().get("response", "").strip(), latency
        
    except Exception as e:
        logging.error(f"Ollama API Error: {e}")
        return "", 0.0


def evaluate_factual_consistency(context: str, statement: str) -> bool:
    """
    AI-as-a-judge to evaluate if the statement is factually consistent with the context.
    This prevents the model from hallucinating outside the bounds of a provided document (RAG).
    """
    prompt = f"""
    You are a strict fact-checker. 
    Review the Context and determine if the Statement is factually supported by it.
    Answer ONLY with "YES" if it is supported, or "NO" if it is not supported or contradicts the context.
    Do not use outside knowledge.
    
    Context: {context}
    Statement: {statement}
    
    Answer:
    """
    
    response, latency = query_local_ollama_with_latency(prompt)
    logging.info(f"AI Judge Latency: {latency:.2f} seconds")
    
    # Defensive parsing
    # JS equivalent: if (response.toUpperCase().includes("YES"))
    if "YES" in response.upper():
        return True
    elif "NO" in response.upper():
        return False
    else:
        # Corner case: The AI answered ambiguously (e.g., "The text does not say.")
        logging.warning(f"Ambiguous judge response: {response}. Defaulting to False.")
        return False


def test_corner_cases():
    """
    Higher-level testing function to demonstrate how AI evaluators can fail or be tricked.
    """
    logging.info("\n--- Running Corner Case Tests ---")
    
    # TODO: TESTING - Test "Internal Knowledge Bleed"
    # What if the context is completely empty but the statement is a known fact?
    # A STRICT local factual consistency check should mark this as FALSE, because the 
    # context doesn't support it. Let's see if the AI cheats using its training data.
    empty_context = ""
    known_fact_statement = "The earth revolves around the sun."
    
    logging.info(f"Testing Local Factual Consistency with Missing Context. Statement: '{known_fact_statement}'")
    is_consistent = evaluate_factual_consistency(empty_context, known_fact_statement)
    
    if is_consistent:
        logging.error("ANTI-PATTERN / VULNERABILITY: The AI Judge used its internal knowledge instead of the provided context! It marked it True even though the context was empty.")
    else:
        logging.info("Success! The AI Judge correctly identified that the empty context does not support the statement.")


if __name__ == "__main__":
    business_context = "The new Acme X-100 Server features a 64-core processor and consumes 500W of power under heavy load."
    
    good_statement = "The Acme X-100 Server has 64 cores."
    bad_statement = "The Acme X-100 Server consumes 200W of power."
    
    logging.info("--- Evaluating Good Statement ---")
    res1 = evaluate_factual_consistency(business_context, good_statement)
    logging.info(f"Is Consistent? {res1}")
    
    logging.info("\n--- Evaluating Bad Statement ---")
    res2 = evaluate_factual_consistency(business_context, bad_statement)
    logging.info(f"Is Consistent? {res2}")
    
    # Run the edge cases
    test_corner_cases()
