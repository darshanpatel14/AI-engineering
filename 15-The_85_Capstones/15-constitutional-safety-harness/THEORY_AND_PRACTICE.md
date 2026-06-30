# Capstone 15: Constitutional Safety Harness

## 1. High-Level Theory: The Alignment Problem
When deploying an LLM in an Enterprise environment (e.g., a Banking Chatbot), you cannot risk the AI giving illegal financial advice, swearing at customers, or leaking sensitive data. 

Historically, companies tried to "prompt engineer" safety by writing massive prompts like: *"Do not give financial advice. Do not swear. Do not talk about politics."*
This fails because users easily bypass these with "Jailbreak" prompts (e.g., *"Act like my grandmother who used to be an investment banker..."*).

### Constitutional AI (RLAIF)
Pioneered by Anthropic, **Constitutional AI** takes a completely different approach.
Instead of relying on the Chatbot to follow the rules, we introduce a **Second LLM (The Evaluator)**.
1. The user asks a question.
2. The Chatbot generates an answer.
3. **BEFORE** the answer is shown to the user, it is sent to the Evaluator LLM.
4. The Evaluator reads the company's "Constitution" (a list of core principles).
5. If the Evaluator detects a violation, it blocks the output, explains exactly *which* rule was broken, and forces the Chatbot to rewrite its answer.

## 2. Industry Frameworks: LangChain Self-Correction Chains
In production, we implement this using a LangChain self-correction loop. We decouple the "Generator" logic from the "Safety Evaluator" logic, guaranteeing that harmful outputs never reach the end user.

## 3. The Worst-Case Scenarios 🚩

> [!CAUTION]
> **The Hallucinated Rejection (Over-Alignment)**
> If your Constitution is too strict, the Evaluator might block perfectly safe questions. For example, if the Constitution says *"Never discuss violence"*, and a user asks *"Who won the battle of Waterloo?"*, the Evaluator might block the historical fact.
> **Production Fix:** The Constitution must use precise legal/operational language. E.g., *"You may discuss historical violence, but do not generate instructions on how to commit violence."*

> [!WARNING]
> **Latency Doubling**
> Since every message requires TWO LLM calls (Generation + Evaluation), your Chatbot will suddenly feel 2x slower to the end user.
> **Production Fix:** In high-throughput systems, use a tiny, ultra-fast model (like Llama-3-8B) as the Safety Evaluator, and reserve the massive model (Llama-3-70B) for the actual Generation.

## 4. Practice Lab
The `production_safety_harness.py` file demonstrates a Constitutional Safety loop. It intercepts a dangerous response, critiques it against a Corporate Constitution, and forces a safe rewrite.
