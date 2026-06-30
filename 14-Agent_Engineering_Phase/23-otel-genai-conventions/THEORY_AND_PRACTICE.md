# Topic 23: OpenTelemetry (OTel) GenAI Conventions

## 1. High-Level Theory: Standardizing the Black Box
In Phase 13, we discussed OTel briefly. But as you build massive Multi-Agent systems (like CrewAI), tracing becomes exponentially harder. 
If an Agent crashes, you need to know exactly which LLM call, in which step, of which sub-agent caused the failure.

**OTel Semantic Conventions for GenAI** are the newly established industry standards for exactly *what* data should be logged during an Agent's execution.

### The Semantic Conventions
Instead of logging random JSON, the industry agreed on specific OTel attributes:
- `gen_ai.system`: The provider (e.g., `openai`, `anthropic`).
- `gen_ai.request.model`: The model used (e.g., `gpt-4o`).
- `gen_ai.usage.input_tokens`: The prompt token count.
- `gen_ai.usage.output_tokens`: The completion token count.

### Why this matters
Because everyone agreed on these exact variable names, Observability platforms (like Datadog, New Relic, or Langfuse) can automatically ingest these traces and generate beautiful dashboards showing your API costs, token usage, and latency *out of the box*, without you having to configure the UI.

## 2. Industry Standard Frameworks
- **OpenLLMetry (by Traceloop):** An open-source SDK that automatically auto-instruments your Python code (Langchain, OpenAI SDK) to emit these exact OTel standard spans without you writing any logging code.

## 3. The Worst-Case Scenarios 🚩

> [!CAUTION]
> **The Secret Leak in the Trace**
> Standard OTel conventions often encourage logging the `gen_ai.prompt` attribute (the actual text sent to the LLM). If your prompt contains a user's API key or social security number, it will be sent in plain text to Datadog.
> **Production Fix:** You must use the OTel Span Processor to scrub PII (Topic 24) or configure OpenLLMetry to explicitly drop prompt payloads (`TRACELOOP_TRACE_CONTENT=false`).

## 4. Practice Lab
The `production_otel_conventions.py` file demonstrates how adhering to strict semantic conventions allows for automated cost and latency tracking across complex multi-agent systems.
