# Deep Dive Concepts: Evaluating AI Systems

This document explores the core criteria and frameworks used to evaluate an AI product in production.

## 1. Evaluation Criteria
To evaluate a system effectively, you must define criteria across four pillars:

### A. Domain-Specific Capability
*   **What it is:** Can the model do the specific job? (e.g., coding, medical diagnosis, math).
*   **How to test it:** Usually through Exact Evaluation (Functional Correctness, `pass@k` for code, or Multiple Choice Questions).

### B. Generation Capability
*   **What it is:** Is the output safe, fluent, and factually correct?
*   **Factual Consistency:** This is critical for business apps. 
    *   *Local Consistency:* Does the answer match the provided document? (e.g., RAG).
    *   *Global Consistency:* Does the answer match accepted world knowledge?
*   **Self-Delusion (Snowballing Hallucinations):** If a model makes a small factual error early in its response, it will often continue to hallucinate wildly to justify its initial mistake.

### C. Instruction-Following Capability
*   **What it is:** Does the model output exactly what you asked for (e.g., JSON format, word counts, refusing to answer out-of-scope questions)?
*   **How to test it:** Frameworks like `IFEval` test if the model can obey strict, verifiable rules (like "Output exactly 3 bullet points, and wrap the final answer in <target></target> tags").

### D. Latency & Cost Metrics
*   **TTFT (Time To First Token):** How long before the user sees the first word? Crucial for chat interfaces.
*   **TPOT (Time Per Output Token):** How fast does the text stream?
*   *Backend Note:* Asking a model to summarize a massive document might take 5 seconds of "thinking" (high TTFT) before it starts streaming tokens very quickly (low TPOT). 

## 2. Model Selection: Build vs. Buy
When choosing a model, you evaluate **Hard Attributes** (dealbreakers) and **Soft Attributes** (things you can fix).

*   **Data Privacy (Hard):** If you are a bank, sending PII to a commercial API is a massive risk. You *must* host a local model (Buy -> Build).
*   **Functionality (Hard/Soft):** Commercial APIs offer built-in function calling and JSON modes. If you self-host, you must implement these parsing engines yourself.
*   **Cost at Scale (Soft):** Commercial APIs charge per-token. If you process 1 billion tokens a day, the cost is massive. Self-hosting has a high upfront engineering cost, but the marginal cost per token drops drastically at high volumes.

## 3. Designing an Evaluation Pipeline
You cannot rely on a single prompt to test a system. You must build a pipeline:

1.  **Evaluate Components Independently:** In a PDF-extraction app, test the PDF-to-Text parser separately from the Text-to-JSON LLM step.
2.  **Create an Evaluation Guideline:** Define exactly what a "5/5" answer looks like.
3.  **Bootstrapping:** If you only have 100 test questions, randomly sample 100 questions from that pool *with replacement* multiple times to ensure your evaluation score is statistically stable, not a fluke.
