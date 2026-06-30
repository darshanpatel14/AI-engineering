import logging

# --- PREREQUISITES ---
# (We simulate the full Retrieval-Augmented Generation pipeline)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class SimulatedVectorDB:
    def __init__(self):
        # A list of dictionaries (JS: Array of Objects) representing our proprietary data
        self.documents = [
            {"id": "doc1", "text": "The company Wi-Fi password is 'SuperSecret123'."},
            {"id": "doc2", "text": "The CEO is John Doe."},
            {"id": "doc3", "text": "Lunch is served at 12:00 PM."}
        ]
        
    def search(self, query: str, top_k: int = 1) -> list:
        """
        Simulates converting the query to an Embedding vector and doing Cosine Similarity search.
        """
        logging.info(f"   🔍 [VECTOR DB]: Searching 1,000,000 documents for semantic match to '{query}'...")
        
        # We fake the math here using simple string matching
        results = []
        for doc in self.documents:
            if "password" in query.lower() and "password" in doc["text"].lower():
                results.append(doc)
            elif "who" in query.lower() and "CEO" in doc["text"]:
                results.append(doc)
                
        # Return only the top 'k' results (JS: `results.slice(0, top_k)`)
        return results[:top_k]

def build_rag_prompt(user_query: str, retrieved_docs: list) -> str:
    """
    Augments the LLM prompt with the retrieved data.
    """
    # Combine all retrieved text chunks into one massive string
    # (JS: `retrieved_docs.map(doc => doc.text).join('\n')`)
    context_string = "\n".join([doc["text"] for doc in retrieved_docs])
    
    # Defensive Prompt Engineering (Notice the strict rules)
    prompt = f"""
    You are a helpful company assistant. 
    Answer the user's question USING ONLY the provided context below.
    If the answer is not in the context, say "I don't know." Do NOT guess.
    
    <context>
    {context_string}
    </context>
    
    User Question: {user_query}
    """
    return prompt

def run_rag_demo():
    print("\n" + "=" * 50)
    print("🚀 RAG (RETRIEVAL-AUGMENTED GENERATION)")
    print("=" * 50)
    
    vector_db = SimulatedVectorDB()
    user_question = "What is the company Wi-Fi password?"
    
    logging.info(f"▶️ [USER QUESTION]: {user_question}")
    
    # 1. RETRIEVAL
    top_docs = vector_db.search(user_question, top_k=1)
    
    if not top_docs:
        logging.info("   ❌ No relevant documents found.")
        return
        
    logging.info(f"   ✅ [RETRIEVED]: '{top_docs[0]['text']}'\n")
    
    # 2. AUGMENTATION
    logging.info("▶️ [AUGMENTING PROMPT]")
    final_prompt = build_rag_prompt(user_question, top_docs)
    logging.info(final_prompt)
    
    # 3. GENERATION
    logging.info("▶️ [GENERATION]")
    logging.info("   🤖 LLM Output: The company Wi-Fi password is 'SuperSecret123'.")

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("RAG cures Hallucinations and provides access to proprietary data.")
    print("By searching a Vector DB for exactly what the user is asking about,")
    print("and pasting that text directly into the prompt, you restrict the LLM")
    print("from making things up. It transforms the LLM from a 'know-it-all'")
    print("into a highly intelligent 'reading-comprehension' engine.")

if __name__ == "__main__":
    print("\n=== TOPIC 11-06: RAG ===\n")
    run_rag_demo()
