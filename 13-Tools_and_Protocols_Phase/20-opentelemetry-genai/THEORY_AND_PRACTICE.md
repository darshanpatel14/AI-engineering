# Topic 20: OpenTelemetry for GenAI

## 1. High-Level Theory: The Black Box Problem
In traditional software, if a user clicks a button and it crashes, you check Datadog or Sentry. You see a perfect Stack Trace: `Button Click -> API Route -> DB Query -> NullPointerException`.

If a user asks an AI Agent to do something, and it fails, the Agent is a total Black Box. 
You don't know *why* the LLM decided to call a specific tool. You don't know what Prompt it was using at the time. You don't know how many tokens were consumed during that specific thought loop.

**OpenTelemetry for GenAI (OTel)** solves this.
It is an industry-standard framework for Distributed Tracing, specifically adapted for LLMs. 

### How it works
Every time your Agent does something, you wrap it in an OTel **Span**.
You create a Span for the `User Request`, a child Span for the `LLM API Call` (logging the prompt, the model used, and the token count), and a child Span for the `Tool Execution` (logging the JSON arguments).
All of this is streamed to an Observability Platform (like Langfuse or Datadog) so you can visually debug the Agent's exact thought process.

## 2. Industry Standard Frameworks
- **LangSmith / Langfuse / Braintrust:** Platforms explicitly built for GenAI tracing.
- **OpenTelemetry (OTel):** The underlying CNCF standard protocol used to transmit the trace data.

## 3. The Worst-Case Scenarios 🚩

> [!CAUTION]
> **The PII Leak in Traces**
> If your Agent processes medical records, and you blindly log every LLM prompt to Datadog using OpenTelemetry, you have just committed a massive HIPAA violation by logging sensitive patient data into a third-party observability platform.
> **Production Fix:** You must implement a "PII Scrubber" middleware in your OTel pipeline. Before any Span is exported over the network, it must regex-replace social security numbers, emails, and names with `[REDACTED]`.

## 4. Practice Lab
The `production_otel.py` file simulates the concept of Distributed Tracing using Spans to peek inside the "Black Box" of an Agent's reasoning loop.
