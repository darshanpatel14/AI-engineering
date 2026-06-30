import logging
import os

# --- PREREQUISITES ---
# pip install langchain langchain-community chromadb sentence-transformers
# Ollama running locally: `ollama run llama3.2:1b`

logging.basicConfig(level=logging.INFO, format='%(message)s')

try:
    from langchain_community.document_loaders.generic import GenericLoader
    from langchain_community.document_loaders.parsers import LanguageParser
    from langchain.text_splitter import Language, RecursiveCharacterTextSplitter
    from langchain_community.embeddings import HuggingFaceEmbeddings
    from langchain_community.vectorstores import Chroma
    from langchain_community.chat_models import ChatOllama
    from langchain.chains import create_retrieval_chain
    from langchain.chains.combine_documents import create_stuff_documents_chain
    from langchain_core.prompts import ChatPromptTemplate
except ImportError:
    logging.error("Missing libraries! Run: pip install langchain langchain-community chromadb sentence-transformers")
    exit()

# ==========================================
# ENTERPRISE COMPONENT 1: AST-AWARE PARSING
# ==========================================
def ingest_codebase(repo_path: str):
    """
    Crawls a local directory, parses python files, and chunks them intelligently.
    """
    logging.info(f"🔍 [SCAN] Crawling repository: {repo_path}...")
    
    if not os.path.exists(repo_path):
        logging.error(f"Path {repo_path} does not exist.")
        return None

    # 1. The GenericLoader + LanguageParser
    # This doesn't just read text; it understands Python Syntax.
    loader = GenericLoader.from_filesystem(
        repo_path,
        glob="**/*",
        suffixes=[".py"],
        exclude=["**/non-utf8-encoding.py", "venv", "__pycache__"],
        parser=LanguageParser(language=Language.PYTHON, parser_threshold=500),
    )
    docs = loader.load()
    logging.info(f"Loaded {len(docs)} python files.")

    # 2. The Language-Aware Splitter
    # Standard splitters cut at periods (.). Code splitters cut at classes and defs.
    # [WORST CASE MITIGATION]: chunk_overlap ensures that if a massive function IS sliced, 
    # the LLM at least gets 50 characters of overlapping context to stitch it together.
    python_splitter = RecursiveCharacterTextSplitter.from_language(
        language=Language.PYTHON, 
        chunk_size=1000, 
        chunk_overlap=50
    )
    texts = python_splitter.split_documents(docs)
    logging.info(f"Chunked into {len(texts)} distinct logical code blocks.")
    return texts

# ==========================================
# ENTERPRISE COMPONENT 2: THE VECTOR DB
# ==========================================
def create_code_vector_db(texts):
    """Embeds the code chunks and stores them in ChromaDB."""
    logging.info("🧠 [EMBED] Generating embeddings and building Vector DB...")
    embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
    
    # In production, specify a persist_directory so you don't rebuild the DB every run.
    db = Chroma.from_documents(texts, embeddings)
    logging.info("✅ Database built successfully.")
    return db

# ==========================================
# ENTERPRISE COMPONENT 3: THE RAG CHAIN
# ==========================================
def query_codebase(db, user_query: str):
    """Executes a semantic search against the code DB and asks the LLM to answer."""
    logging.info(f"\nUser Query: '{user_query}'")
    
    llm = ChatOllama(model="llama3.2:1b", temperature=0) # Temp=0 because code requires high precision
    
    # We explicitly instruct the LLM to provide code snippets.
    system_prompt = (
        "You are a Senior Staff Engineer reviewing a codebase. "
        "Use the provided code snippets to answer the user's question. "
        "If the answer is not in the code snippets, explicitly say 'I cannot find the answer in the provided codebase context.' "
        "Do NOT hallucinate code that doesn't exist in the context.\n\n"
        "Context:\n{context}"
    )
    
    prompt = ChatPromptTemplate.from_messages([
        ("system", system_prompt),
        ("human", "{input}"),
    ])
    
    # Fetch top 4 most relevant code blocks
    retriever = db.as_retriever(search_kwargs={"k": 4})
    
    question_answer_chain = create_stuff_documents_chain(llm, prompt)
    rag_chain = create_retrieval_chain(retriever, question_answer_chain)
    
    logging.info("🤖 Agent is scanning retrieved files and generating response...")
    response = rag_chain.invoke({"input": user_query})
    
    print("\n" + "="*50)
    print("🤖 CODEBASE AGENT RESPONSE")
    print("="*50)
    print(response["answer"])

if __name__ == "__main__":
    # Let's run this RAG on itself! (Or any folder you point it to)
    # We will point it to the Chapter 15 master directory so it can "read" our Capstone scripts.
    target_repo = "/Volumes/Mac Os - Data/Users/darshan/AI engineering/15-The_85_Capstones/"
    
    print("--- PROJECT 02: CODEBASE RAG ---")
    chunks = ingest_codebase(target_repo)
    if chunks:
        vector_db = create_code_vector_db(chunks)
        
        # Test Query
        test_query = "In the terminal native coding agent (production_agent.py), how do you prevent the AI from entering an infinite loop when it hits a bug?"
        query_codebase(vector_db, test_query)
