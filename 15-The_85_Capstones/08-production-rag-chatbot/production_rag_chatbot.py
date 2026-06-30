import logging

# --- PREREQUISITES ---
# pip install langchain langchain-community chromadb langchain-postgres psycopg2-binary sentence-transformers
# Ollama running locally: `ollama run llama3.2:1b`
# PostgreSQL running locally on port 5432

logging.basicConfig(level=logging.INFO, format='%(message)s')

try:
    from langchain_community.chat_models import ChatOllama
    from langchain_community.embeddings import HuggingFaceEmbeddings
    from langchain_community.vectorstores import Chroma
    from langchain.chains import create_retrieval_chain, create_history_aware_retriever
    from langchain.chains.combine_documents import create_stuff_documents_chain
    from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
    from langchain_postgres import PostgresChatMessageHistory
    from langchain_core.runnables.history import RunnableWithMessageHistory
except ImportError:
    logging.error("Missing libraries! Run: pip install langchain chromadb langchain-postgres psycopg2-binary sentence-transformers")
    exit()

# ==========================================
# ENTERPRISE COMPONENT 1: VECTOR DB (KNOWLEDGE)
# ==========================================
def setup_mock_vector_db():
    """Simulates a pre-loaded Vector DB containing company knowledge."""
    embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
    # Mocking data that was previously chunked and embedded
    texts = [
        "The Enterprise License costs $500 per month.",
        "The Pro License costs $50 per month and supports up to 5 users.",
        "To reset a password, the user must contact IT support."
    ]
    # In production, we'd add metadata like {"tenant_id": "org_123"} to prevent data leakage!
    return Chroma.from_texts(texts, embeddings).as_retriever(search_kwargs={"k": 2})

# ==========================================
# ENTERPRISE COMPONENT 2: SQL DB (MEMORY)
# ==========================================
DB_CONNECTION = "postgresql://postgres:mysecretpassword@localhost:5432/postgres"

def get_session_history(session_id: str):
    """Retrieves chat history from Postgres based on a unique Session ID."""
    PostgresChatMessageHistory.create_tables(DB_CONNECTION, "rag_chat_logs")
    return PostgresChatMessageHistory(
        table_name="rag_chat_logs",
        session_id=session_id,
        connection_string=DB_CONNECTION,
    )

# ==========================================
# ENTERPRISE COMPONENT 3: THE DUAL-CHAIN
# ==========================================
def build_production_chatbot():
    """Builds the History-Aware RAG Chain."""
    llm = ChatOllama(model="llama3.2:1b", temperature=0)
    retriever = setup_mock_vector_db()
    
    # --- CHAIN 1: The Query Rewriter ---
    # This chain looks at the history. If history says "Let's talk about the Pro License", 
    # and the user asks "How much does it cost?", this chain rewrites the search query to "How much does the Pro License cost?"
    contextualize_q_system_prompt = (
        "Given a chat history and the latest user question "
        "which might reference context in the chat history, "
        "formulate a standalone question which can be understood "
        "without the chat history. Do NOT answer the question, just reformulate it."
    )
    contextualize_q_prompt = ChatPromptTemplate.from_messages([
        ("system", contextualize_q_system_prompt),
        MessagesPlaceholder("chat_history"), # Injects Postgres History here
        ("human", "{input}"),
    ])
    history_aware_retriever = create_history_aware_retriever(llm, retriever, contextualize_q_prompt)
    
    # --- CHAIN 2: The Final Answer Generator ---
    system_prompt = (
        "You are an assistant for question-answering tasks. "
        "Use the following retrieved context to answer the question. "
        "If you don't know the answer, say that you don't know.\n\n"
        "Context: {context}"
    )
    qa_prompt = ChatPromptTemplate.from_messages([
        ("system", system_prompt),
        MessagesPlaceholder("chat_history"), # Inject Postgres History here again so the LLM remembers the tone
        ("human", "{input}"),
    ])
    question_answer_chain = create_stuff_documents_chain(llm, qa_prompt)
    
    # Combine them
    rag_chain = create_retrieval_chain(history_aware_retriever, question_answer_chain)
    
    # --- CHAIN 3: The Memory Wrapper ---
    # This automatically intercepts the input/output and saves it to Postgres
    return RunnableWithMessageHistory(
        rag_chain,
        get_session_history,
        input_messages_key="input",
        history_messages_key="chat_history",
        output_messages_key="answer"
    )

if __name__ == "__main__":
    print("\n=== PROJECT 08: PRODUCTION RAG CHATBOT ===\n")
    
    chatbot = build_production_chatbot()
    user_session = "enterprise_user_001"
    
    logging.info("🗣️ User: 'Tell me about the Pro License.'")
    response1 = chatbot.invoke(
        {"input": "Tell me about the Pro License."},
        config={"configurable": {"session_id": user_session}}
    )
    print(f"🤖 Bot: {response1['answer']}\n")
    
    # This next question tests the Memory and the Query Rewriter!
    # "it" refers to the Pro License, which is stored in Postgres.
    logging.info("🗣️ User: 'How much does it cost?'")
    response2 = chatbot.invoke(
        {"input": "How much does it cost?"},
        config={"configurable": {"session_id": user_session}}
    )
    print(f"🤖 Bot: {response2['answer']}\n")
