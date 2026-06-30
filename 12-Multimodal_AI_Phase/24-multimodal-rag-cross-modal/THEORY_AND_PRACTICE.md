# Topic 24: Multimodal RAG (Cross-Modal Retrieval)

## 1. High-Level Theory: The Shared Vector Space
Topic 23 (ColPali) was about embedding document pages. 
But what if you are building an E-Commerce search engine? You have a database of Product Titles (Text), Product Descriptions (Text), and Product Photos (Images).

**Cross-Modal Retrieval** allows a user to:
1. Upload a picture of a red shoe, and retrieve the *Text Description* of that shoe.
2. Type "Red shoe for running", and retrieve the *Image* of the shoe.

### How it works
This relies on the CLIP architecture (Topic 02). 
Because CLIP trains Text and Images in the exact same mathematical space, the Vector for the image of the red shoe is almost identical to the Vector for the text "Red shoe".
When a user uploads a photo, you embed the photo into a Vector, and perform a standard Cosine Similarity search against your database of Text Vectors!

## 2. Industry Standard Frameworks
- **Pinecone / Weaviate / Milvus:** Standard vector databases.
- **Jina CLIP / Nomic Embed Vision:** State-of-the-art embedding models designed specifically for E-Commerce and Cross-Modal search.

## 3. The Worst-Case Scenarios 🚩

> [!CAUTION]
> **The Modality Gap**
> Even with great models, Text Vectors and Image Vectors naturally cluster slightly apart in high-dimensional space (The Modality Gap). If you search with an Image, the top 5 results might be other Images, but the Text descriptions might be ranked #15, even if they are perfectly relevant.
> **Production Fix:** Never rely on pure Cross-Modal search for production. Always use **Hybrid Search**. Combine the Cross-Modal Vector Search with a traditional keyword search (BM25) to ensure high relevance.

## 4. Practice Lab
The `production_mmrag.py` file simulates Cross-Modal RAG, showing how a user searching with a string of text can successfully retrieve an Image file from a database using Cosine Similarity.
