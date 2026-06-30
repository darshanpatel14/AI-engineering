import logging
import time

# --- PREREQUISITES ---
# (We simulate OpenTelemetry GenAI Semantic Conventions)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class MockOTelSpan:
    """Simulates an OpenTelemetry Span."""
    def __init__(self, name: str):
        self.name = name
        self.attributes = {}
        self.start_time = time.time()
        
    def set_attribute(self, key: str, value: any):
        self.attributes[key] = value
        
    def end(self):
        duration = time.time() - self.start_time
        logging.info(f"\n   📊 [OTel SPAN ENDED]: '{self.name}' ({duration:.2f}s)")
        for k, v in self.attributes.items():
            logging.info(f"      - {k}: {v}")

def run_agent_with_otel_conventions():
    """
    [ENTERPRISE COMPONENT]: Tracing an LLM call with strict OTel GenAI tags.
    """
    logging.info("▶️ [SYSTEM]: Starting Agent Task...")
    
    # 1. Start the parent span (The Agent Execution)
    agent_span = MockOTelSpan("Agent.ExecuteTask")
    
    time.sleep(0.5)
    
    # 2. Start the child span (The LLM API Call)
    llm_span = MockOTelSpan("chat.completions.create")
    
    # Apply strict GenAI Semantic Conventions
    llm_span.set_attribute("gen_ai.system", "openai")
    llm_span.set_attribute("gen_ai.request.model", "gpt-4o")
    llm_span.set_attribute("gen_ai.request.temperature", 0.7)
    
    # [CRITICAL MITIGATION]: Notice we do NOT log the raw prompt here
    # to avoid leaking PII into the observability backend.
    
    time.sleep(1) # Simulate network latency
    
    # Simulate API response
    llm_span.set_attribute("gen_ai.response.finish_reason", "stop")
    llm_span.set_attribute("gen_ai.usage.input_tokens", 1450)
    llm_span.set_attribute("gen_ai.usage.output_tokens", 250)
    
    # End child span
    llm_span.end()
    
    # End parent span
    agent_span.end()

def run_otel_demo():
    print("\n" + "=" * 50)
    print("🚀 OTEL GENAI CONVENTIONS")
    print("=" * 50)
    
    run_agent_with_otel_conventions()
    
    print("\n" + "=" * 50)
    print("📈 ARCHITECTURE TAKEAWAY")
    print("=" * 50)
    print("Standard logging is dead for AI Agents. You must use Distributed Tracing.")
    print("By adhering to the OTel GenAI Semantic Conventions, your agent traces")
    print("will automatically populate dashboards in Datadog, Grafana, or LangSmith")
    print("with accurate token counts, model names, and latency metrics.")

if __name__ == "__main__":
    print("\n=== TOPIC 14-23: OTEL GENAI CONVENTIONS ===\n")
    run_otel_demo()
