import logging
import time

# --- PREREQUISITES ---
# (We simulate OpenTelemetry Distributed Tracing for an AI Agent)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class SimulatedOTelTracer:
    def start_span(self, name: str):
        logging.info(f"   🔍 [OTel SPAN START]: {name}")
        return time.time()
        
    def end_span(self, name: str, start_time: float, attributes: dict):
        duration = (time.time() - start_time) * 1000
        logging.info(f"   🔍 [OTel SPAN END]: {name} ({duration:.1f}ms) | Attrs: {attributes}")

def run_otel_demo():
    print("\n" + "=" * 50)
    print("🚀 OPENTELEMETRY FOR GENAI (DISTRIBUTED TRACING)")
    print("=" * 50)
    
    tracer = SimulatedOTelTracer()
    
    logging.info("▶️ [USER]: 'What is the weather?'")
    
    # 1. Root Span: The entire request
    t_root = tracer.start_span("agent_execution")
    
    # 2. Child Span: The LLM Call
    t_llm = tracer.start_span("llm_api_call")
    time.sleep(0.5) # Simulate API latency
    tracer.end_span("llm_api_call", t_llm, {"model": "gpt-4o", "prompt_tokens": 42, "completion_tokens": 15})
    
    # 3. Child Span: The Tool Execution
    t_tool = tracer.start_span("tool_execution_get_weather")
    time.sleep(0.2)
    tracer.end_span("tool_execution_get_weather", t_tool, {"tool": "get_weather", "args": {"location": "nyc"}})
    
    # End Root Span
    tracer.end_span("agent_execution", t_root, {"success": True})

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("AI Agents are black boxes. Without OpenTelemetry (OTel), debugging an")
    print("Agent that hallucinated or called the wrong tool is impossible. By wrapping")
    print("every LLM call and every Tool call in an OTel Span, you can visualize")
    print("the exact timeline, token usage, and prompts in tools like Langfuse or Datadog.")

if __name__ == "__main__":
    print("\n=== TOPIC 13-20: OPENTELEMETRY ===\n")
    run_otel_demo()
