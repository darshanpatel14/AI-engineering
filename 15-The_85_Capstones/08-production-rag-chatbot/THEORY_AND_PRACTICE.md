# Capstone 08: Production RAG Chatbot

## 1. High-Level Theory: The Dual-Database Architecture
A basic "prototype" RAG system just takes a user's question, searches a PDF, and spits out an answer. But what happens if the user follows up with: *"Wait, can you explain that last point again?"*

The system will fail. It doesn't remember the "last point". 

To build a **Production RAG Chatbot**, you must manage two completely separate memory streams simultaneously:
1. **The Knowledge Base (Vector DB):** ChromaDB stores your PDFs, Code, and Docs. It is queried using Semantic Search.
2. **The Session Memory (SQL DB):** PostgreSQL stores the back-and-forth chat history. It is queried using the user's `session_id`.

When a user asks a question, the backend must combine the retrieved facts from the Vector DB *with* the past conversation from the SQL DB, and feed them both into the LLM context window.

## 2. Industry Frameworks: LangChain `create_history_aware_retriever`
If a user asks *"How much does it cost?"*, the Vector DB will struggle to search for "it". 
In production, we use a "History Aware Retriever". This is a preliminary LLM call that looks at the chat history, realizes "it" refers to the "Enterprise License", and rewrites the search query to *"How much does the Enterprise License cost?"* before querying the Vector DB.

## 3. The Worst-Case Scenarios 🚩

> [!CAUTION]
> **The Memory Overflow Crash**
> If a user chats with your bot for 3 hours, the Postgres database will store 500 messages. If you inject all 500 messages into the LLM's prompt, you will instantly exceed the token limit and crash the system.
> **Production Fix:** Implement a `trim_messages` utility. The prompt should only ever contain the last 10 back-and-forth exchanges. Older messages remain in the Postgres DB for analytics, but are truncated from the active prompt.

> [!WARNING]
> **Cross-Tenant Data Leakage**
> If User A asks about their private tax returns, and you accidentally leak User B's tax returns into the Vector DB search results.
> **Production Fix:** Vector DBs must implement **Metadata Filtering**. Every chunk in ChromaDB must be tagged with a `user_id`. The search query MUST hardcode a filter: `filter={"user_id": current_user}`.

## 4. Practice Lab
The `production_rag_chatbot.py` file demonstrates a full dual-database architecture. It connects to Postgres for infinite session history, ChromaDB for document retrieval, and uses a query-rewriting chain to handle complex follow-up questions safely.
