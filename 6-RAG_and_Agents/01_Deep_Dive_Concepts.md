# Deep Dive Concepts: RAG & Agents

This document explores the backend architecture and mathematical concepts powering RAG systems and autonomous AI Agents.

## 1. Retrieval Algorithms (Sparse vs. Dense)
Retrieval is a century-old computer science problem. AI introduced "Dense" retrieval, but "Sparse" retrieval is still heavily used.

*   **Sparse Retrieval (Term-based):** Algorithms like TF-IDF and **BM25** (used in Elasticsearch). They represent documents as sparse vectors (mostly zeroes, with ones where specific keywords appear).
    *   *Pros:* Extremely fast, exact keyword matching (great for finding specific names or error codes like `EADDRNOTAVAIL`).
    *   *Cons:* Fails at semantic understanding. Searching "Transformer" might return documents about electrical grids instead of AI.
*   **Dense Retrieval (Embedding-based):** Uses an AI Embedding model to convert text into dense, high-dimensional vectors (e.g., arrays of 1536 float numbers). 
    *   *Pros:* Retrieves based on meaning/semantics. "Dog" will match with "Puppy".
    *   *Cons:* Computationally heavy. Requires specialized Vector Databases.

*   **Hybrid Search & Reranking:** The industry standard. Use a fast, cheap Sparse retriever to grab 100 candidate documents, then use a heavier Dense model to "Rerank" the top 5 to inject into the prompt. Scores are combined using algorithms like **Reciprocal Rank Fusion (RRF)**.

## 2. Vector Search Bottlenecks
Finding the closest vector in a database of billions of vectors using exact math (K-Nearest Neighbors) is too slow. Vector DBs use **Approximate Nearest Neighbor (ANN)** algorithms to trade a little accuracy for massive speed gains.

*   **HNSW (Hierarchical Navigable Small World):** Constructs a multi-layer graph where nodes are vectors. Very fast query times, but requires massive memory (RAM) to hold the index.
*   **Product Quantization (PQ):** Compresses vectors by breaking them into sub-vectors and clustering them, saving massive amounts of memory but losing precision.

## 3. RAG with Tabular Data
Injecting a massive database table into a prompt blows up the Context Window and destroys latency. 
*   **The Text-to-SQL Pattern:** Instead of retrieving rows, you retrieve the database *schema*. You prompt the AI: "Given this schema, write a Postgres SQL query to find the top 5 products." 
*   The backend safely executes the SQL, and the structured result is returned to the AI to summarize for the user.

## 4. Agents & Planning Architectures
An agent is an AI model that can perceive an environment, plan, and execute tools. 

*   **ReAct (Reason + Act):** A popular framework where the model is forced to think aloud before acting. The loop is: `Thought -> Action -> Observation -> (Repeat until finished)`.
*   **Reflexion:** An agent framework split into two modules. One agent acts, and a separate "Evaluator" agent looks at the outcome, critiques it, and tells the first agent what it did wrong so it can try again.

## 5. Memory Management
Because Agents loop multiple times, their context window fills up quickly. You must build memory systems:
*   **Short-Term Memory:** The literal prompt context window. Usually managed via FIFO (First In, First Out) by dropping the oldest messages.
*   **Long-Term Memory:** Saving the chat history as embeddings in a Vector DB, and using RAG to fetch old memories when they become relevant to the current conversation.
