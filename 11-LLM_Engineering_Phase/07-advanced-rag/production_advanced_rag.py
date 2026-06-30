import logging
import time

# --- PREREQUISITES ---
# (We simulate Advanced RAG: Query Rewriting and Re-ranking)

logging.basicConfig(level=logging.INFO, format='%(message)s')

def llm_query_rewriter(raw_query: str) -> list[str]:
    """
    Simulates using a fast, cheap LLM to expand a user's bad query into 3 highly-optimized queries.
    This guarantees we won't miss the document in the Vector DB due to bad phrasing.
    """
    logging.info("   ✍️ [QUERY REWRITER]: Calling fast LLM to expand query...")
    time.sleep(0.5) # Simulate API call
    
    # We return an array of 3 strings (JS: `[string, string, string]`)
    if "q3 revenue" in raw_query.lower():
        return [
            raw_query, # Always include the original
            "third quarter earnings and profits",
            "Q3 financial results income"
        ]
    return [raw_query]

class SimulatedVectorDB:
    def __init__(self):
        self.db = [
            {"id": 1, "text": "Our third quarter earnings were incredible, topping $50M."},
            {"id": 2, "text": "The marketing budget was $2M."},
            {"id": 3, "text": "Q2 revenue was $40M."}
        ]
        
    def search(self, queries: list[str]) -> list[dict]:
        logging.info(f"   🔍 [VECTOR DB]: Searching against {len(queries)} different queries...")
        
        results = []
        for q in queries:
            for doc in self.db:
                # We simulate a semantic hit
                if "third quarter" in q.lower() and "third quarter" in doc["text"].lower():
                    if doc not in results: # Prevent duplicates (JS: `if (!results.includes(doc))`)
                        results.append(doc)
        return results

def run_advanced_rag_demo():
    print("\n" + "=" * 50)
    print("🚀 ADVANCED RAG (QUERY EXPANSION)")
    print("=" * 50)
    
    vector_db = SimulatedVectorDB()
    user_query = "What was our Q3 revenue?"
    
    logging.info(f"▶️ [USER QUESTION]: '{user_query}'")
    
    # SCENARIO A: BASIC RAG (Fails)
    logging.info("\n▶️ [SCENARIO A: BASIC RAG]")
    basic_results = vector_db.search([user_query])
    if not basic_results:
        logging.warning("   ❌ FAILED: The DB didn't find 'Q3 revenue' because the document said 'third quarter earnings'.")
        
    # SCENARIO B: ADVANCED RAG (Succeeds)
    logging.info("\n▶️ [SCENARIO B: ADVANCED RAG]")
    expanded_queries = llm_query_rewriter(user_query)
    logging.info(f"   Expanded to: {expanded_queries}")
    
    advanced_results = vector_db.search(expanded_queries)
    if advanced_results:
        logging.info(f"   ✅ SUCCESS: Document Found: '{advanced_results[0]['text']}'")

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("Users write terrible search queries. If you pass a terrible query")
    print("directly into a Vector DB, you will get terrible results (Basic RAG).")
    print("Advanced RAG pipelines intercept the user's query, use an LLM to")
    print("rewrite it, expand it, or fix typos, and THEN search the database.")
    print("This drastically improves retrieval accuracy at the cost of slight latency.")

if __name__ == "__main__":
    print("\n=== TOPIC 11-07: ADVANCED RAG ===\n")
    run_advanced_rag_demo()
