# Deep Dive Concepts: Architecture & Feedback

This document breaks down the system-level patterns required to run AI in production safely.

## 1. The Centralized Model Gateway (Model Router)
In traditional software, microservices talk to a database. In AI software, microservices talk to models. 
*   **The Problem:** If Team A uses OpenAI, Team B uses Anthropic, and Team C uses local Ollama, you have a security and billing nightmare. API keys are scattered, and there is no central logging.
*   **The Solution (Gateway):** All internal apps send standard HTTP requests to an internal Gateway. The Gateway manages API keys, strips out PII, enforces rate limits per team, routes the request to the best model, logs the prompt/response to a telemetry database, and returns the result to the microservice.

### Graceful Degradation & Failovers
If the OpenAI API returns a `503 Service Unavailable`, the Gateway intercepts it, seamlessly forwards the same prompt to Anthropic (or local Ollama), and returns the answer. The end-user never knows an outage occurred.

## 2. The Data Flywheel
Models degrade over time as the world changes (Data Drift). To combat this, you need a flywheel.
1.  **Deploy** the model.
2.  **Collect** feedback from users.
3.  **Curate** the feedback (humans rewrite the bad answers).
4.  **Finetune** the model on the new, curated data.
5.  **Deploy** the better model. (Repeat).

## 3. User Feedback Mechanisms
Getting feedback is incredibly hard because users are lazy.

*   **Explicit Feedback:** The classic 👍 / 👎 buttons. 
    *   *Pros:* High signal-to-noise ratio. You know exactly what the user thought.
    *   *Cons:* Very low volume. Only ~1% of users will ever click these buttons.
*   **Implicit Feedback:** Tracking user behavior.
    *   Did they copy the text to their clipboard? (Usually positive).
    *   Did they immediately regenerate the response? (Usually negative).
    *   Did they immediately close the app? (Negative).
    *   *Pros:* High volume (you have data on 100% of interactions).
    *   *Cons:* High noise. Needs statistical smoothing to be useful.

## 4. Shadow Mode Deployments
When you finetune a new model (e.g., `v2.0`), you don't want to break production if it hallucinates.
*   In **Shadow Mode**, the Gateway sends the user's prompt to both `v1.0` and `v2.0`. 
*   The user only sees the response from `v1.0`. 
*   The response from `v2.0` is saved to a database. 
*   Engineers can then compare `v1.0` vs `v2.0` offline over 10,000 real-world queries to definitively prove `v2.0` is safer before routing live traffic to it.
