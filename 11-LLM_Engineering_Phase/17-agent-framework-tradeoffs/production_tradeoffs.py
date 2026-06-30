import logging
import json
import time

# --- PREREQUISITES ---
# pip install requests
# (We use pure requests to simulate the RAW SDK experience, zero frameworks!)

logging.basicConfig(level=logging.INFO, format='%(message)s')

def run_frameworkless_demo():
    """Demonstrates a production-grade LLM call with ZERO frameworks."""
    
    # ==========================================
    # ENTERPRISE COMPONENT 1: RAW HTTP CLIENT
    # ==========================================
    # By using the raw SDK (or requests), we have 100% control over the payload.
    # No hidden prompts, no framework bloat.
    
    # We mock the Ollama local API here, but it's identical to OpenAI's REST API.
    url = "http://localhost:11434/api/generate"
    
    user_input = "Extract the user details: 'John Doe is a 30 year old Python dev.'"
    
    # We construct the EXACT prompt. We know exactly what the model sees.
    payload = {
        "model": "llama3.2:1b",
        "prompt": f"System: Extract data to JSON. ONLY output JSON.\nUser: {user_input}",
        "stream": False,
        "format": "json" # Native JSON mode
    }
    
    logging.info("🚀 [FRAMEWORKLESS] Sending raw HTTP payload...")
    start_time = time.time()
    
    try:
        import requests
        # In a real setup, this connects to your local Ollama or OpenAI
        response = requests.post(url, json=payload, timeout=10)
        
        if response.status_code == 200:
            result = response.json()["response"]
            
            end_time = time.time()
            logging.info(f"✅ Success! (Latency: {end_time - start_time:.2f}s)")
            
            # Since we forced JSON mode, we can parse it instantly using standard Python
            parsed_data = json.loads(result)
            print("\n" + "=" * 50)
            print("📦 PARSED JSON DATA")
            print("=" * 50)
            print(json.dumps(parsed_data, indent=2))
            
    except requests.exceptions.ConnectionError:
        logging.warning("⚠️ Local Ollama is not running. Mocking response for demo...")
        
        # Mocking the JSON response for the laptop lab
        mock_result = '{"name": "John Doe", "age": 30, "skills": ["Python"]}'
        parsed_data = json.loads(mock_result)
        
        print("\n" + "=" * 50)
        print("📦 PARSED JSON DATA (MOCK)")
        print("=" * 50)
        print(json.dumps(parsed_data, indent=2))
        
        print("\nNotice how we achieved Structured Outputs without Pydantic or LangChain?")
        print("Sometimes, less is more.")

if __name__ == "__main__":
    print("\n=== TOPIC 17: AGENT FRAMEWORK TRADEOFFS ===\n")
    run_frameworkless_demo()
