# Topic 06: Retrieval-Augmented Generation (RAG)

## 1. High-Level Theory: Giving AI a Library Card
LLMs are frozen in time. If GPT-4 finished training in 2023, it knows absolutely nothing about your company's proprietary codebase written in 2024. 

**Retrieval-Augmented Generation (RAG)** solves this by giving the LLM a search engine.
Instead of relying on the LLM's internal memory (which hallucinates), you:
1. **Retrieve:** Search your private database for the exact paragraphs relevant to the user's question.
2. **Augment:** Paste those paragraphs into the prompt (Context Engineering).
3. **Generate:** Tell the LLM "Answer the user's question *using only the text I just pasted above*."

### The RAG Pipeline:
- **Ingestion:** Convert all your PDFs/Docs into Vectors (Embeddings) and store them in a Vector Database.
- **Retrieval:** Convert the User's question into a Vector, use Cosine Similarity to find the top 3 closest matching Docs.
- **Generation:** Send the User Question + Top 3 Docs to the LLM.

## 2. Industry Standard Frameworks
- **LlamaIndex:** The premier Python/TypeScript framework specifically designed for building RAG pipelines.
- **Vector DBs:** Pinecone, Weaviate, Qdrant, or Postgres (pgvector).

## 3. The Worst-Case Scenarios 🚩

> [!CAUTION]
> **Garbage In, Garbage Out (Chunking Failures)**
> If you take a 100-page PDF and chunk it by just slicing every 500 characters, you might slice a sentence exactly in half. When retrieved, the LLM will see broken, context-less fragments and hallucinate.
> **Production Fix:** Use Semantic Chunking. Break documents logically by Headers, Paragraphs, or Markdown structures so every chunk retains full context.

## 4. Practice Lab
The `production_rag.py` file demonstrates a complete, end-to-end RAG pipeline, simulating the vector database search and the final augmented prompt generation.
