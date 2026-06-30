import json
import logging
from typing import List, Dict, Any

# Configure logging to see the output in the console
logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')

class MockLLMClient:
    """
    A mock client to simulate interacting with a Foundation Model API 
    like OpenAI's GPT-4 or Anthropic's Claude.
    """
    def generate(self, prompt: str) -> str:
        # In a real app, this makes a network request to the AI API.
        # Here, we simulate a successful JSON extraction.
        # We are simply taking the last word of the prompt to simulate the AI finding a "subject".
        extracted_word = prompt.split()[-1].strip("'")
        
        # Simulating the AI returning a JSON string
        return f'{{"status": "success", "extracted_entities": ["{extracted_word}"]}}'


def process_event_stream(events: List[Dict[str, Any]]) -> None:
    """
    Simulates consuming from a message queue (like Kafka) and applying an AI model
    to extract structured data from unstructured text.
    """
    llm = MockLLMClient()
    
    for event in events:
        logging.info(f"--- Processing Event ID: {event['id']} ---")
        
        # 1. Extract raw unstructured data from the payload
        raw_text = event.get("payload", "")
        
        # 2. Construct the prompt (Prompt Engineering)
        # We instruct the model on its role and the exact format we expect.
        prompt = f"""
        System: You are an entity extraction service. Output valid JSON only. Do not include conversational filler.
        User: Extract the primary subject from the following text: '{raw_text}'
        """
        
        try:
            # 3. Invoke the AI API 
            # Note: In a real system, this is a network call that can take seconds (high latency).
            response_str = llm.generate(prompt)
            
            # 4. Defensive Post-processing
            # AI outputs are probabilistic; they might return invalid JSON. 
            # We must wrap the parsing in a try-except block.
            structured_data = json.loads(response_str)
            
            # 5. Emit to downstream system
            logging.info(f"Success! Enriched Data: {structured_data}\n")
            
        except json.JSONDecodeError:
            # Red Flag: Models fail instruction-following. Always handle parsing errors.
            logging.error(f"Failed to parse model output for event {event['id']}. The AI did not return valid JSON.")
            # In a real system, send this to a Dead Letter Queue (DLQ) for human review.
            
        except Exception as e:
            logging.error(f"An unexpected error occurred: {e}")

def test_corner_cases():
    """
    Higher-level testing function to demonstrate how things get worse when 
    bad data or wrong arguments are passed into our pipeline.
    """
    logging.info("\n--- Running Corner Case Tests ---")
    
    # TODO: TESTING - Try passing a completely empty payload or None.
    # What happens when your upstream Kafka topic sends malformed data?
    bad_events = [
        {"id": "evt_error_1", "payload": None}, # ANTI-PATTERN: Fails on string operations if not handled
        {"id": "evt_error_2"} # Missing payload key entirely
    ]
    
    # The pipeline should handle these gracefully without crashing the whole service.
    # Let's see how our defensive programming holds up!
    try:
        process_event_stream(bad_events)
    except Exception as e:
        logging.error(f"CRITICAL PIPELINE CRASH: {e}")
        logging.info("See? If we don't sanitize inputs before hitting the AI, the whole backend crashes!")

if __name__ == "__main__":
    # Mock data representing unstructured logs or customer messages
    mock_events = [
        {"id": "evt_001", "payload": "Customer requested a refund for order 12345"},
        {"id": "evt_002", "payload": "Database server node-01 is experiencing high CPU"}
    ]
    
    # Run the pipeline
    process_event_stream(mock_events)
    
    # Run edge cases
    test_corner_cases()
