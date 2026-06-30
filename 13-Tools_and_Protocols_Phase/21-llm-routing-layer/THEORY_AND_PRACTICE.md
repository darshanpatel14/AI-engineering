# Topic 21: LLM Routing Layer

## 1. High-Level Theory: The Dispatcher
If you build an AI application with 50 tools, passing all 50 tool schemas to a single LLM request (like GPT-4) is a bad idea.
1. It consumes thousands of tokens per request just to read the schemas.
2. The LLM gets confused (Attention Decay) and might pick the wrong tool because there are too many options.
3. GPT-4 is expensive. If the user just says "Hi", you don't need GPT-4 to read 50 schemas.

The **Routing Layer** pattern solves this.
Instead of one massive LLM call, you make two.
1. **The Router (Fast/Cheap Model):** You pass a very small, high-level schema to a fast model like Haiku or GPT-4o-mini. "Is the user asking for [HR_TOOLS], [DEV_TOOLS], or [CHITCHAT]?"
2. **The Specialist (Smart Model):** If the Router picks `[HR_TOOLS]`, you make a second LLM call to a smarter model (like Sonnet), passing *only* the 5 HR tool schemas.

### Why this matters
Routing Layers cut AI API costs by up to 80% and drastically increase the accuracy of tool selection because the Specialist model has a highly focused, uncluttered context window.

## 2. Industry Standard Frameworks
- **Semantic Router:** A popular library for routing requests based on Vector Similarity before even hitting an LLM.
- **LangChain / LlamaIndex:** Both heavily rely on Router/Dispatcher patterns.

## 3. The Worst-Case Scenarios 🚩

> [!CAUTION]
> **The Misclassification Drop**
> If your Router is *too* cheap or *too* fast, it might misclassify a complex query. If a user asks "Write a Python script to calculate my payroll", the Router might see "Python" and route to `[DEV_TOOLS]`, dropping the `[HR_TOOLS]`. The Specialist model will then fail because it doesn't have the payroll tool.
> **Production Fix:** If the Specialist model realizes it cannot solve the problem with its given tools, it must have a `fallback_to_router` tool to bounce the request back up the chain.

## 4. Practice Lab
The `production_routing.py` file simulates the LLM Routing Layer, demonstrating how a cheap model categorizes intent to save money and improve the accuracy of the heavy-duty execution model.
