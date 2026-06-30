import logging
import requests
import time
import uuid

# --- PREREQUISITES ---
# 1. Ollama running locally: `ollama run llama3.2:1b`

logging.basicConfig(level=logging.INFO, format='%(message)s')

class ModelGateway:
    """
    A simulated Centralized Model Gateway.
    All internal microservices must route their AI requests through this class.
    """
    def __init__(self):
        # JS Equivalent: this.telemetryDb = [];
        self.telemetry_db = []
        self.primary_url = "http://localhost:11434/api/generate"
        self.primary_model = "llama3.2:1b"
        
    def _log_telemetry(self, request_id: str, prompt: str, response: str, latency: float, status: str):
        """Asynchronously saves interaction data. Crucial for the Data Flywheel."""
        log_entry = {
            "req_id": request_id,
            "prompt": prompt,
            "response": response,
            "latency": latency,
            "status": status,
            "user_feedback": None # To be updated later if the user clicks 👎
        }
        self.telemetry_db.append(log_entry)
        logging.info(f"    [TELEMETRY] Logged request {request_id} ({status})")

    def _fallback_provider(self, prompt: str) -> str:
        """A simulated fallback to a backup provider (e.g., Anthropic or a smaller local model)"""
        logging.warning("    [GATEWAY] Primary provider failed. Rerouting to Fallback Provider...")
        time.sleep(0.5) # Simulate network call
        return "I am the Fallback Provider. I am answering because the primary model crashed."

    def generate(self, prompt: str, simulate_crash: bool = False) -> tuple:
        """
        Routes the request, handles errors, and enforces fallbacks.
        """
        request_id = str(uuid.uuid4())[:8]
        start_time = time.time()
        
        payload = {
            "model": self.primary_model,
            "prompt": prompt,
            "stream": False
        }
        
        try:
            if simulate_crash:
                # Intentionally trigger an error to test the Gateway's resilience
                raise requests.exceptions.ConnectionError("Simulated API Outage!")
                
            response = requests.post(self.primary_url, json=payload, timeout=10.0)
            response.raise_for_status() 
            output = response.json().get("response", "").strip()
            
            latency = time.time() - start_time
            self._log_telemetry(request_id, prompt, output, latency, "SUCCESS")
            return output, request_id
            
        except Exception as e:
            logging.error(f"    [GATEWAY ERROR] {e}")
            
            # THE MAGIC OF THE GATEWAY: Graceful Failover
            fallback_output = self._fallback_provider(prompt)
            latency = time.time() - start_time
            
            self._log_telemetry(request_id, prompt, fallback_output, latency, "DEGRADED_FALLBACK")
            return fallback_output, request_id

    def register_feedback(self, request_id: str, is_positive: bool):
        """
        Simulates an API endpoint where the frontend sends a Thumbs Up/Down.
        """
        for log in self.telemetry_db:
            if log["req_id"] == request_id:
                log["user_feedback"] = "POSITIVE" if is_positive else "NEGATIVE"
                logging.info(f"\n[DATA FLYWHEEL] Feedback received for {request_id}: {log['user_feedback']}")
                
                if not is_positive:
                    logging.info("-> This failed prompt will be sent to the Engineering Team for rewriting and added to the next SFT dataset!")
                return
        logging.warning("Feedback received for unknown Request ID.")


def test_corner_cases():
    """
    TODO: TESTING - API Outage & Failover
    """
    logging.info("\n=== CORNER CASES: Complete Provider Outage ===")
    
    # What happens if your cloud provider goes down on Black Friday?
    # If microservices talked to the API directly, the whole app crashes.
    # Because we use a Model Gateway, the user never notices.
    gateway = ModelGateway()
    
    query = "Why is my screen frozen?"
    logging.info(f"User Query: '{query}'")
    
    # We pass simulate_crash=True to mimic a 503 Service Unavailable error from Ollama/OpenAI
    output, req_id = gateway.generate(query, simulate_crash=True)
    
    logging.info(f"User Receives: '{output}'")
    logging.info("Notice how the app didn't crash? The Gateway saved the day by routing to the fallback.")


if __name__ == "__main__":
    gateway = ModelGateway()
    
    logging.info("=== ARCHITECTURE DEMO: The Model Gateway & Flywheel ===")
    
    # 1. Normal Request
    query = "What is the primary color of the sky?"
    logging.info(f"\nUser asks: '{query}'")
    
    output, req_id = gateway.generate(query)
    logging.info(f"AI Output: {output}")
    
    # 2. Simulating User Feedback (Implicit/Explicit)
    # The user hated the answer and clicked the 👎 button.
    # The frontend calls our feedback API:
    gateway.register_feedback(req_id, is_positive=False)
    
    # 3. Test Failover
    test_corner_cases()
