import logging
import requests
import re
import hashlib

# --- PREREQUISITES ---
# 1. Ollama running locally: `ollama run llama3.2:1b`

logging.basicConfig(level=logging.INFO, format='%(message)s')
OLLAMA_API_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "llama3.2:1b"

def query_local_ollama(prompt: str) -> str:
    """Sends a prompt to the local Ollama instance."""
    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False,
        "options": {"temperature": 0.8} # High temp for creative synthetic data
    }
    try:
        response = requests.post(OLLAMA_API_URL, json=payload, timeout=30.0)
        response.raise_for_status() 
        return response.json().get("response", "").strip()
    except Exception as e:
        logging.error(f"Ollama API Error: {e}")
        return ""

def generate_synthetic_data(seed_prompt: str) -> list:
    """
    Simulates the Self-Instruct framework. We ask the model to generate 
    more examples similar to the seed prompt.
    """
    logging.info("\n--- Step 1: Synthetic Data Generation ---")
    generation_prompt = f"""
    I am building a dataset of customer service complaints.
    Here is a seed example of a complaint: '{seed_prompt}'
    
    Generate 2 more completely different complaints. 
    Separate them with the '|' character. Do not include numbers or bullet points.
    """
    
    raw_output = query_local_ollama(generation_prompt)
    
    # JS Equivalent: const syntheticRows = rawOutput.split('|').map(s => s.trim());
    synthetic_rows = [row.strip() for row in raw_output.split('|') if row.strip()]
    
    logging.info(f"Generated {len(synthetic_rows)} synthetic rows.")
    return synthetic_rows

class DatasetFilter:
    """
    A backend data-processing pipeline to scrub raw data before finetuning.
    """
    def __init__(self):
        # JS Equivalent: this.seenHashes = new Set();
        self.seen_hashes = set()
        
    def _exact_deduplication(self, text: str) -> bool:
        """Returns True if duplicate, False if unique."""
        # JS Equivalent: const hash = crypto.createHash('md5').update(text).digest('hex');
        text_hash = hashlib.md5(text.lower().encode('utf-8')).hexdigest()
        if text_hash in self.seen_hashes:
            return True
        self.seen_hashes.add(text_hash)
        return False
        
    def _scrub_pii(self, text: str) -> str:
        """Removes Social Security Numbers and Emails."""
        # JS Equivalent: text.replace(/\d{3}-\d{2}-\d{4}/g, '<SSN_REMOVED>')
        text = re.sub(r'\d{3}-\d{2}-\d{4}', '<SSN_REMOVED>', text)
        text = re.sub(r'[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+', '<EMAIL_REMOVED>', text)
        return text

    def process(self, raw_data: list) -> list:
        logging.info("\n--- Step 2: Running Data Filters ---")
        clean_data = []
        
        for index, row in enumerate(raw_data):
            logging.info(f"Processing Row {index + 1}...")
            
            # 1. Deduplication Check
            if self._exact_deduplication(row):
                logging.warning("    [DROP] Exact duplicate found. Discarding.")
                continue
                
            # 2. PII Scrubbing
            scrubbed_row = self._scrub_pii(row)
            if scrubbed_row != row:
                logging.warning("    [MODIFY] PII detected and redacted.")
                
            clean_data.append(scrubbed_row)
            
        return clean_data


def test_corner_cases():
    """
    TODO: TESTING - Data Leakage and Overfitting
    """
    logging.info("\n=== CORNER CASES: PII Leakage & Duplication ===")
    
    # We simulate a dataset that contains massive vulnerabilities.
    malicious_dataset = [
        "My account is locked. My email is john.doe@secretcompany.com and my SSN is 123-45-6789.", # PII Leak!
        "The app crashed on startup.", # Normal
        "The app crashed on startup.", # EXACT DUPLICATE (Causes Overfitting)
    ]
    
    logging.info("Raw Malicious Dataset:")
    for d in malicious_dataset:
        logging.info(f" - {d}")
        
    pipeline = DatasetFilter()
    cleaned_dataset = pipeline.process(malicious_dataset)
    
    logging.info("\nFinal Cleaned Dataset Ready for JSONL Formatting:")
    for c in cleaned_dataset:
        logging.info(f" -> {c}")
        
    if "john.doe@secretcompany.com" in cleaned_dataset[0] or "123-45-6789" in cleaned_dataset[0]:
         logging.error("CRITICAL FAILURE: PII leaked into the training dataset!")
    elif len(cleaned_dataset) == 3:
         logging.error("CRITICAL FAILURE: Duplicate data was allowed into the training dataset!")
    else:
         logging.info("\nSuccess! The backend pipeline successfully protected the training data.")


if __name__ == "__main__":
    # 1. Generate Synthetic Data
    seed = "The shipping was delayed by 3 weeks and I want a refund."
    synthetic_data = generate_synthetic_data(seed)
    
    # 2. Add some messy data manually to prove our filters work
    synthetic_data.append("Please email me at support@fake.com.")
    synthetic_data.append(synthetic_data[0]) # Force a duplicate
    
    # 3. Process the dataset
    filter_pipeline = DatasetFilter()
    final_data = filter_pipeline.process(synthetic_data)
    
    # 4. Run Edge Cases
    test_corner_cases()
