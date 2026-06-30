import json
import logging
import os
from typing import List, Dict, Any

# JS equivalent: console.log setup
logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')

# --- DATASET ENGINEERING FOR SFT ---
# When you finetune a model (like on OpenAI's platform or HuggingFace), 
# you cannot just upload a PDF. You must prepare a perfectly formatted JSONL file.
# JSONL = JSON Lines. Every single line in the file is an independent JSON object.

def create_mock_sft_dataset(file_path: str):
    """
    Creates a valid JSONL dataset for Supervised Finetuning (SFT).
    We are teaching the model a specific behavior: Translating user intent into a specific JSON schema.
    """
    # JS equivalent: const dataset = [{messages: [...]}, ...]
    dataset = [
        {
            "messages": [
                {"role": "system", "content": "You are an AI assistant that extracts food orders. Output JSON only."},
                {"role": "user", "content": "I'll take two burgers and a large fry."},
                {"role": "assistant", "content": '{"items": [{"name": "burger", "qty": 2}, {"name": "fry", "size": "large", "qty": 1}]}'}
            ]
        },
        {
            "messages": [
                {"role": "system", "content": "You are an AI assistant that extracts food orders. Output JSON only."},
                {"role": "user", "content": "Just a single diet coke please."},
                {"role": "assistant", "content": '{"items": [{"name": "diet coke", "qty": 1}]}'}
            ]
        }
    ]
    
    # Write to JSONL
    # JS equivalent: fs.writeFileSync(file_path, dataset.map(d => JSON.stringify(d)).join('\n'))
    with open(file_path, 'w') as f:
        for entry in dataset:
            f.write(json.dumps(entry) + '\n')
            
    logging.info(f"Successfully created valid dataset at {file_path}")

def validate_jsonl_dataset(file_path: str) -> bool:
    """
    A strict validation function. If you upload a file with a single formatting error,
    your cloud finetuning job will crash, and you might still be billed for the compute time!
    """
    if not os.path.exists(file_path):
        logging.error(f"File not found: {file_path}")
        return False
        
    error_count = 0
    with open(file_path, 'r') as f:
        # JS equivalent: const lines = fs.readFileSync(file_path).split('\n');
        for line_num, line in enumerate(f, start=1):
            if not line.strip():
                continue # Skip empty lines
                
            try:
                # 1. Must be valid JSON
                data = json.loads(line)
                
                # 2. Must contain 'messages' array
                if "messages" not in data or not isinstance(data["messages"], list):
                    logging.error(f"Line {line_num}: Missing or invalid 'messages' array.")
                    error_count += 1
                    continue
                    
                # 3. Each message must have 'role' and 'content'
                for msg_idx, msg in enumerate(data["messages"]):
                    if "role" not in msg or "content" not in msg:
                        logging.error(f"Line {line_num}, Message {msg_idx}: Missing 'role' or 'content'.")
                        error_count += 1
                        
            except json.JSONDecodeError as e:
                logging.error(f"Line {line_num}: Invalid JSON syntax. Error: {e}")
                error_count += 1

    if error_count == 0:
        logging.info("Dataset validation PASSED. Safe to upload for finetuning.")
        return True
    else:
        logging.error(f"Dataset validation FAILED with {error_count} errors.")
        return False


def test_corner_cases():
    """
    TODO: TESTING - Dataset Formatting Failures
    """
    logging.info("\n--- Running Corner Case Tests: Dataset Corruption ---")
    
    # Let's intentionally create a malformed JSONL file.
    # What happens when a backend developer accidentally writes standard JSON instead of JSONL?
    # Or forgets a closing brace?
    bad_file_path = "corrupt_dataset.jsonl"
    
    with open(bad_file_path, 'w') as f:
        f.write('{"messages": [{"role": "system", "content": "Good"}]}\n') # Valid line
        f.write('{"messages": [{"role": "user", "content": "Missing role below" }, {"content": "Oops"}]}\n') # Missing role
        f.write('{"messages": [{"role": "user", "content": "Unclosed string}]}\n') # Invalid JSON syntax
        
    logging.info("Running strict validation on the corrupt dataset...")
    
    # If we didn't run this validation, we would upload the file to OpenAI/HuggingFace
    # and the training job would crash 10 minutes in.
    is_valid = validate_jsonl_dataset(bad_file_path)
    
    if not is_valid:
        logging.info("Success! Our defensive validation script caught the formatting errors before we spent any money.")
        
    # Cleanup
    if os.path.exists(bad_file_path):
        os.remove(bad_file_path)


if __name__ == "__main__":
    valid_file_path = "valid_training_data.jsonl"
    
    logging.info("--- Step 1: Generating Dataset ---")
    create_mock_sft_dataset(valid_file_path)
    
    logging.info("\n--- Step 2: Validating Dataset ---")
    validate_jsonl_dataset(valid_file_path)
    
    test_corner_cases()
    
    # Cleanup
    if os.path.exists(valid_file_path):
        os.remove(valid_file_path)
