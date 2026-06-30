import logging
import json

# --- PREREQUISITES ---
# (We simulate OpenTelemetry GenAI Semantic Conventions)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class StandardizedOTelLogger:
    """Emits logs matching the official CNCF OTel GenAI Spec."""
    def log_llm_span(self, model: str, provider: str, in_tokens: int, out_tokens: int, latency_ms: int):
        
        # Notice the strict naming convention ('gen_ai.xxx')
        span = {
            "name": "chat.completions.create",
            "attributes": {
                "gen_ai.system": provider,
                "gen_ai.request.model": model,
                "gen_ai.usage.input_tokens": in_tokens,
                "gen_ai.usage.output_tokens": out_tokens,
                "gen_ai.latency_ms": latency_ms
            }
        }
        
        logging.info("   📡 [OTel EXPORTER]: Sending standard span to Datadog/Langfuse...")
        logging.info(f"      {json.dumps(span, indent=2)}")
        
        # Calculate cost based on standardized data
        cost = self.calculate_cost(model, in_tokens, out_tokens)
        return cost
        
    def calculate_cost(self, model: str, in_tokens: int, out_tokens: int):
        # A mock cost calculator that relies on the standardized attributes
        if model == "gpt-4o":
            return (in_tokens * 0.005 / 1000) + (out_tokens * 0.015 / 1000)
        return 0

def run_otel_conventions_demo():
    print("\n" + "=" * 50)
    print("🚀 OTEL GENAI SEMANTIC CONVENTIONS")
    print("=" * 50)
    
    logger = StandardizedOTelLogger()
    
    logging.info("▶️ [SCENARIO]: Agent executes 2 LLM calls.")
    
    cost_1 = logger.log_llm_span("gpt-4o", "openai", 1000, 200, 1500)
    cost_2 = logger.log_llm_span("gpt-4o", "openai", 1200, 50, 800)
    
    total_cost = cost_1 + cost_2
    logging.info(f"\n   💵 [DASHBOARD]: Total API Cost calculated automatically: ${total_cost:.5f}")

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("When logging Agent activity, do not invent your own JSON keys.")
    print("Adhere to the 'OpenTelemetry Semantic Conventions for GenAI' (e.g., using")
    print("'gen_ai.usage.input_tokens'). By using standardized keys, external")
    print("dashboards can automatically ingest your data and generate cost/latency")
    print("graphs for your multi-agent systems without any manual configuration.")

if __name__ == "__main__":
    print("\n=== TOPIC 14-23: OTEL CONVENTIONS ===\n")
    run_otel_conventions_demo()
