# Topic 11: Semantic Caching & Cost

## 1. High-Level Theory: Don't Pay Twice
API calls to GPT-4 or Claude 3 are expensive. If 1,000 users ask your application *"What is the company refund policy?"*, you do not want to send that prompt to OpenAI 1,000 times. You will go bankrupt.

Standard caching (like Redis) checks for exact string matches. If User A asks *"What is the refund policy?"* and User B asks *"How do refunds work?"*, a standard Redis cache will say "Those are different strings" and trigger 2 API calls.

**Semantic Caching** uses Embeddings to solve this.
When User B asks *"How do refunds work?"*, the Cache converts the question into a Vector and checks if there are any semantically similar questions already in the cache. It finds User A's question, realizes they mean the exact same thing (Cosine Similarity > 0.95), and returns the cached answer instantly.

### The Benefits:
1. **Cost:** API cost drops to $0.00.
2. **Latency:** Response time drops from 5 seconds to 50 milliseconds.

## 2. Industry Standard Frameworks
- **GPTCache:** The most popular open-source semantic caching framework.
- **Redis (with Vector Search):** Redis now supports vector search natively, allowing you to build your own Semantic Cache easily.

## 3. The Worst-Case Scenarios 🚩

> [!CAUTION]
> **The False Positive Cache Hit**
> If your Cosine Similarity threshold is too low (e.g., 0.70), the cache might think *"How do I delete my account?"* is similar to *"How do I create an account?"* and return the wrong cached answer.
> **Production Fix:** You must tune your similarity threshold aggressively (usually > 0.95) to ensure you only get exact semantic matches.

## 4. Practice Lab
The `production_caching.py` file demonstrates a Semantic Cache catching variations of the same question and returning a cached result without hitting the expensive LLM.
