# Capstone 02: RAG over Codebase

## 1. High-Level Theory: Code is NOT Text
In standard RAG, we chunk text by looking for paragraphs or periods. If you apply a standard text chunker to a Python repository, it will slice right through the middle of a `def process_data():` function. 

If the LLM only receives the bottom half of a function (the return statement), it has absolutely no idea what variables are being used. This destroys retrieval accuracy.

### The Solution: Language-Aware Chunking
To do RAG over a codebase, we must use an **Abstract Syntax Tree (AST)** aware chunker. This algorithm looks for semantic code boundaries:
1. `class` definitions
2. `def` function definitions
3. Logical whitespace

It ensures that entire functions are kept together in a single chunk so the LLM understands the complete logical block.

## 2. Industry Frameworks: LangChain `Language` Splitters
We use LangChain's `RecursiveCharacterTextSplitter.from_language()` which natively supports Python, JS, Go, Rust, etc. We then embed these code chunks into a **ChromaDB** Vector Store. 

## 3. The Worst-Case Scenarios 🚩

> [!CAUTION]
> **The Context Window Explosion (The Monolith)**
> What happens if a developer wrote a massive, 3000-line `utils.py` file? Even an AST-aware chunker will struggle because a single `class` might be larger than your LLM's context window. 
> **Production Fix:** If a chunk exceeds the context limit, you must forcefully slice it and inject metadata headers (e.g., `[File: utils.py | Class: DataProcessor | Part 2]`) into every single slice so the LLM doesn't lose track of where it is.

> [!WARNING]
> **Cross-File Dependencies**
> A user asks: *"How does the login work?"* 
> The Vector DB retrieves `auth.py`, but `auth.py` imports a function from `db.py`. Because `db.py` wasn't retrieved, the LLM hallucinates the database schema.
> **Production Fix:** Implement **Cross-Encoder Reranking** or **Graph RAG**. Instead of just storing raw text, you use a graph database (like Neo4j) to map out exactly which files import which other files, and you retrieve the entire dependency chain.

## 4. Practice Lab
The `production_rag_codebase.py` file contains the enterprise-grade implementation of Code-Aware RAG. It includes extreme line-by-line comments explaining how to parse, embed, and query a code repository safely.
