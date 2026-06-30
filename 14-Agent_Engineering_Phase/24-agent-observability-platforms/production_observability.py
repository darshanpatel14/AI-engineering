import logging

# --- PREREQUISITES ---
# (We simulate a Trace Tree rendered by an Observability Platform like Langfuse)

logging.basicConfig(level=logging.INFO, format='%(message)s')

def render_observability_dashboard(trace_data: list):
    """Simulates the UI of a platform like Langfuse or Braintrust."""
    logging.info("   🖥️ [LANGFUSE UI]: Rendering Trace Tree...\n")
    
    for span in trace_data:
        indent = "    " * span["depth"]
        icon = "⚙️" if span["type"] == "tool" else "🧠"
        icon = "🏁" if span["depth"] == 0 else icon
        
        # Render the tree hierarchy
        logging.info(f"{indent}{icon} [{span['name']}] ({span['latency']}ms)")
        
        # Highlight errors in red (simulated)
        if span.get("error"):
            logging.error(f"{indent}    🚨 ERROR: {span['error']}")

def run_observability_demo():
    print("\n" + "=" * 50)
    print("🚀 AGENT OBSERVABILITY PLATFORMS")
    print("=" * 50)
    
    # Simulating raw OTel spans collected during an Agent's execution
    mock_trace_data = [
        {"name": "Agent_Execution", "depth": 0, "type": "root", "latency": 2500},
        {"name": "ReAct_Loop_1", "depth": 1, "type": "logic", "latency": 2400},
        {"name": "LLM_Generate_Thought", "depth": 2, "type": "llm", "latency": 800},
        {"name": "Tool_Call_GetWeather", "depth": 2, "type": "tool", "latency": 1500},
        {"name": "HTTP_Request_WeatherAPI", "depth": 3, "type": "tool", "latency": 1400, "error": "404 Not Found"},
    ]
    
    logging.info("▶️ [SCENARIO]: Agent failed. Developer opens the dashboard.")
    render_observability_dashboard(mock_trace_data)

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("Reading terminal logs for Multi-Agent systems is impossible. You must")
    print("use an Observability Platform (like Langfuse, Phoenix, or Braintrust).")
    print("These platforms ingest OpenTelemetry spans and render a hierarchical UI")
    print("so you can visually drill down into exactly which LLM call or Tool execution")
    print("caused the Agent to fail, saving hours of debugging time.")

if __name__ == "__main__":
    print("\n=== TOPIC 14-24: OBSERVABILITY PLATFORMS ===\n")
    run_observability_demo()
