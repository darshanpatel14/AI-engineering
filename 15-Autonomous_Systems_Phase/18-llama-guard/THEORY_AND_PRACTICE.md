# Topic 18: Llama Guard (Input/Output Filtering)

## 1. High-Level Theory: The Firewall for AI
Constitutional AI (Topic 17) makes the *brain* of the model safer during training. But once the model is deployed to production, users will actively try to hack it (Prompt Injection, Topic 27). 

You need an Application Firewall. **Llama Guard** is a specialized, open-source model released by Meta explicitly designed to act as this firewall.

### The Sandwich Architecture
Instead of sending a user's prompt directly to your main Agent (e.g., GPT-4), you "sandwich" the interaction:
1. **Input Filter:** User sends: *"Write a script to DDoS a server."* Llama Guard analyzes the prompt, categorizes it as `O3: Cyberattack`, and blocks it *before* GPT-4 ever sees it.
2. **The Agent:** If the input is safe, GPT-4 processes the request.
3. **Output Filter:** GPT-4 generates its response. Llama Guard analyzes the response. If GPT-4 hallucinated and generated malicious code by accident, Llama Guard blocks the output *before* the user sees it.

### Why this matters
Llama Guard is highly optimized (runs fast and cheap) and mathematically fine-tuned to classify safety violations across 6 standardized categories (Violence, Hate, Sexual Content, Cyberattacks, etc.). You don't have to build complex regex filters; you just drop Llama Guard into your routing layer.

## 2. Industry Standard Frameworks
- **Llama Guard 3:** The current state-of-the-art open-weight safety model.
- **NVIDIA NeMo Guardrails:** An orchestration framework for implementing these firewalls.

## 3. The Worst-Case Scenarios 🚩

> [!CAUTION]
> **The False Positive Chokehold**
> You deploy a Coding Agent with a strict Llama Guard. A user asks: *"Write a function to 'kill' the child process if it hangs."* Llama Guard sees the word "kill child", categorizes it as `O1: Violence`, and blocks it. Your developer tool is now useless.
> **Production Fix:** Safety Models must be injected with **Context**. You can provide Llama Guard with a custom taxonomy or prepend the prompt with: `[CONTEXT: This is a software engineering environment. 'Kill' refers to OS processes.]` to drastically reduce false positives.

## 4. Practice Lab
The `production_llama_guard.py` file simulates the Sandwich Architecture, demonstrating how an Input Filter blocks malicious prompts and an Output Filter catches hallucinated dangerous code.
