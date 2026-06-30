# Topic 05: Context Engineering

## 1. High-Level Theory: The Lost in the Middle Phenomenon
Modern LLMs can accept massive amounts of text in a single prompt (up to 2 Million tokens in Gemini 1.5 Pro). This is called the **Context Window**.
However, just because an LLM *can* read a 1,000-page book doesn't mean it remembers all of it perfectly.

Research shows that LLMs suffer from the **"Lost in the Middle"** phenomenon.
If you give an LLM a massive document and ask a question:
- If the answer is at the very **beginning** (Top), it will find it.
- If the answer is at the very **end** (Bottom), it will find it.
- If the answer is buried in the **middle**, its accuracy drops by up to 50%.

### The Engineering Solution
Context Engineering is the practice of manipulating the order of information injected into a prompt. You must forcibly re-rank information so that the most critical, highly-relevant data is placed at the very end of the prompt (closest to where the LLM starts generating its answer).

## 2. Industry Standard Frameworks
- **LangChain Document Transformers:** Tools that automatically re-order your context arrays before injecting them into the prompt.
- **Cohere Rerank:** An API that scores how relevant a chunk of text is to the user's question, allowing you to sort them perfectly.

## 3. The Worst-Case Scenarios 🚩

> [!CAUTION]
> **The Context Stuffing Trap**
> Naive developers think "I have a 128k context window, I'll just dump all 50 PDFs into the prompt!" This destroys latency, costs a fortune in API tokens, and results in terrible answers due to the 'Lost in the Middle' effect.
> **Production Fix:** Always filter and re-rank context. Only inject the top 3-5 most relevant chunks of text into the prompt.

## 4. Practice Lab
The `production_context.py` file demonstrates how to simulate the "Lost in the Middle" effect and how to fix it by mathematically re-ordering the array of context chunks before building the prompt.
