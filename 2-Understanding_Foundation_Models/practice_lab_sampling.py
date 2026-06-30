import json
import logging
from typing import Dict, Any

# Ensure you have ollama installed and running locally:
# 1. Install from https://ollama.com/
# 2. Run in terminal: `ollama run llama3.2:1b` (or whichever small model you have)
# 3. pip install requests

import requests

logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')

OLLAMA_API_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "llama3.2:1b" # Change this to whatever model you have pulled in Ollama

def query_local_ollama(prompt: str, temperature: float = 0.0, require_json: bool = False) -> str:
    """
    Sends a query to a locally hosted Ollama model.
    """
    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False,
        "options": {
            # --- SAMPLING PARAMETERS EXPLAINED ---
            # When an AI predicts the next word, it calculates a probability for EVERY word in its vocabulary.
            # These parameters control how we "roll the dice" to pick the next word from those probabilities.
            
            # 1. TEMPERATURE (The Chaos Dial)
            # Default is usually 0.7 or 0.8. 
            # 0.0 = Greedy. No dice roll. ALWAYS picks the #1 most likely word. Best for coding, JSON, logic.
            # > 1.0 = Flattens the probabilities, making weird/rare words more likely to be chosen. High creativity, high hallucination risk.
            "temperature": temperature,
            
            # 2. TOP_P (Nucleus Sampling - The Dynamic Cutoff)
            # 0.9 means: sort all words by probability, start adding them up, and stop when the total hits 90%.
            # Throw away everything else. If the model is very confident, this might only leave 2 words. 
            # If uncertain, it might leave 50 words. It dynamically trims the "long tail" of bad options.
            "top_p": 0.9, 
            
            # 3. TOP_K (The Hard Cutoff)
            # 40 means: sort all words by probability, keep exactly the top 40, and throw away the remaining 99,960 words.
            # This acts as a hard safety net to ensure the model NEVER picks a completely nonsensical word, 
            # even if the temperature is set very high.
            "top_k": 40   
        }
    }
    
    if require_json:
        # Many modern APIs (and Ollama) support forcing JSON mode.
        # This forces the underlying probability distribution to ONLY output valid JSON characters.
        payload["format"] = "json"

    try:
        # > [!WARNING] Corner Case: Timeouts
        # Local models can be slow depending on your hardware. 
        # Always set a timeout in production so your backend queue doesn't lock up forever.
        response = requests.post(OLLAMA_API_URL, json=payload, timeout=30.0)
        
        # > [!WARNING] Corner Case: Non-200 Responses
        # The Ollama server might be down, or the model might not be downloaded.
        response.raise_for_status() 
        
        return response.json().get("response", "")
        
    except requests.exceptions.ConnectionError:
        logging.error("Could not connect to Ollama. Is the server running? (Run 'ollama serve')")
        return ""
    except requests.exceptions.Timeout:
        logging.error("Ollama took too long to respond. The context might be too large.")
        return ""


def run_practice_lab():
    logging.info("--- Experiment 1: Creative Generation (High Temperature) ---")
    creative_prompt = "Write a one-sentence marketing slogan for a spaceship that runs on coffee."
    
    # High temperature flattens the distribution, leading to weirder, more creative tokens.
    slogan = query_local_ollama(creative_prompt, temperature=0.9)
    logging.info(f"Creative Output: {slogan.strip()}\n")

    
    logging.info("--- Experiment 2: Deterministic Structured Output (Low Temperature) ---")
    data_extraction_prompt = """
    Extract the customer name and order total from the following text.
    Return ONLY a JSON object with keys "name" and "total".
    Text: "Hey, my name is John Doe and I just paid $45.50 for these shoes, but they are broken."
    """
    
    # Low temperature (0.0) makes the model greedy, picking only the most probable tokens.
    # We also use the `require_json` flag to force the grammar.
    structured_response = query_local_ollama(data_extraction_prompt, temperature=0.0, require_json=True)
    
    try:
        # ANTI-PATTERN: Blindly trusting the output.
        # NEVER do this: data = eval(structured_response) -> HUGE security risk!
        
        # CORRECT PATTERN: Safely parse JSON and validate schema
        parsed_data = json.loads(structured_response)
        
        # Defensive programming: Check if the keys we expect actually exist.
        # AI models often hallucinate keys if the prompt isn't perfectly clear.
        if "name" in parsed_data and "total" in parsed_data:
            logging.info(f"Successfully extracted structured data: {parsed_data}")
        else:
            logging.warning(f"JSON parsed, but missing expected keys. Output was: {parsed_data}")
            
    except json.JSONDecodeError:
        # Corner Case: The model hallucinated trailing text or markdown backticks (```json).
        logging.error(f"Failed to parse JSON. Raw output was: \n{structured_response}")

def test_corner_cases():
    """
    Higher-level testing function to demonstrate sampling failures.
    """
    logging.info("\n--- Running Corner Case Tests ---")
    
    # TODO: TESTING - Try setting temperature to an absurdly high number (e.g., 5.0) 
    # while requiring JSON. Watch how the model's logic completely collapses.
    absurd_temp_prompt = "Output a JSON object with the key 'animal' and value 'cat'."
    
    logging.info("Testing Absurd Temperature (Temperature = 5.0)")
    try:
        # The model will likely hallucinate wild characters and fail to produce valid JSON.
        bad_response = query_local_ollama(absurd_temp_prompt, temperature=5.0, require_json=True)
        logging.info(f"Output: {bad_response}")
    except Exception as e:
        logging.error(f"Failed gracefully: {e}")

    # TODO: TESTING - Try passing a massive prompt (100k+ tokens) to see a Timeout Error.
    # If a user maliciously sends a 10MB text file, your API might hang forever.
    # Uncomment the line below to test it (Warning: Might freeze your local machine briefly).
    # massive_prompt = "Hello " * 100000 
    # query_local_ollama(massive_prompt)

if __name__ == "__main__":
    run_practice_lab()
    test_corner_cases()
