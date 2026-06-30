# Topic 07: Advanced RAG

## 1. High-Level Theory: Fixing Basic RAG
Basic RAG (converting a query to a vector and searching) is brittle.
If a user asks: *"What was our Q3 revenue?"*, the Vector DB looks for documents containing the words "Q3" and "revenue".
But what if the document says *"In the third quarter, we made $10M"*? The Vector DB might miss it entirely because the semantic overlap isn't strong enough.

**Advanced RAG** introduces pipelines to fix the search before it even hits the Vector DB.

### Key Advanced Techniques:
1. **Query Expansion / Rewrite:** Using a fast, cheap LLM to rewrite the user's query into 5 different variations (e.g., "Q3 revenue", "third quarter earnings", "Q3 profits"). You search the DB with all 5.
2. **Hybrid Search:** Combining mathematical Vector Search (Embeddings) with old-school Keyword Search (BM25/Elasticsearch). You get the best of both worlds.
3. **Re-ranking:** You retrieve the Top 20 documents, then use a specialized AI (like Cohere Rerank) to mathematically score and sort them, keeping only the true Top 5 for the final prompt.

## 2. Industry Standard Frameworks
- **Cohere Rerank / BGE-Reranker:** These models do not generate text; they only exist to score the relevance of Document A to Query B.
- **HyDE (Hypothetical Document Embeddings):** A technique where the LLM tries to *guess* the answer, and you use that guess to search the DB instead of the user's question.

## 3. The Worst-Case Scenarios 🚩

> [!CAUTION]
> **Latency Bloat**
> Advanced RAG means calling an LLM to rewrite the query, hitting the DB 5 times, calling a Reranker, and then calling the final LLM. This can take 5+ seconds.
> **Production Fix:** You must use ultra-fast, cheap models (like Llama 3 8B or GPT-4o-mini) for the Query Rewriting step, and stream the final output to the user so they aren't staring at a loading spinner.

## 4. Practice Lab
The `production_advanced_rag.py` file demonstrates Query Rewriting, showing how a single bad user query can be expanded to guarantee a database hit.
