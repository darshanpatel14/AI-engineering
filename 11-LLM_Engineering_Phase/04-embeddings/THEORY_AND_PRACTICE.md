# Topic 04: Embeddings

## 1. High-Level Theory: AI's Search Engine
How do you find similar documents in a database of a million PDFs?
Traditional search uses Keyword matching (e.g., Elasticsearch). If you search "dog", it finds "dog". It will completely miss a document that only uses the word "puppy".

**Embeddings solve Semantic Search.**
An Embedding model converts text into a massive array of floats (e.g., `[0.15, -0.88, 1.02... ]`). 
This array is a mathematical coordinate in a 1,536-dimensional space.
Concepts that mean the same thing end up placed physically close to each other in this space. "Dog" and "Puppy" will have coordinates that are practically touching.

### Cosine Similarity
To figure out how similar two documents are, you don't read them. You just take their two float arrays (Vectors) and measure the angle between them using a simple math formula called **Cosine Similarity**. If the angle is 0, they are identical.

## 2. Industry Standard Frameworks
- **Vector Databases:** You can't store millions of massive Float32 arrays in standard PostgreSQL (without pgvector). You use specialized databases like Pinecone, Milvus, or Qdrant.
- **Models:** OpenAI's `text-embedding-3`, or open-source `bge-m3`.

## 3. The Worst-Case Scenarios 🚩

> [!CAUTION]
> **The Curse of Dimensionality**
> An array of 1,536 floats takes up a lot of memory. A million documents will crash your RAM.
> **Production Fix:** Modern engineering uses **Quantization** on embeddings (converting the Float32 arrays to Binary arrays). This speeds up search by 40x and cuts memory usage by 96%, with almost zero loss in accuracy.

## 4. Practice Lab
The `production_embeddings.py` file demonstrates how vectors work, and calculates the Cosine Similarity between them to prove that "dog" and "puppy" match mathematically.
