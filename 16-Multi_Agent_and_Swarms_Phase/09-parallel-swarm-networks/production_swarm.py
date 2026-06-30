import logging
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
import random

# --- PREREQUISITES ---
# (We simulate a Map-Reduce Parallel Swarm analyzing documents)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class WorkerAgent:
    """The Map Node: Analyzes a single piece of data."""
    def analyze_document(self, doc_id: int) -> dict:
        # Simulate API Latency and Jitter
        time.sleep(random.uniform(0.5, 1.5))
        
        # Simulate finding a good candidate occasionally
        score = random.randint(1, 100)
        
        return {"doc_id": doc_id, "score": score}

class SynthesizerAgent:
    """The Reduce Node: Aggregates the parallel results."""
    def synthesize(self, results: list) -> dict:
        logging.info("   🧠 [SYNTHESIZER]: Gathering all swarm data...")
        time.sleep(1)
        
        # Sort and return top candidate
        sorted_results = sorted(results, key=lambda x: x["score"], reverse=True)
        top_candidate = sorted_results[0]
        
        logging.info(f"   🏆 [SYNTHESIZER]: Best candidate is Doc {top_candidate['doc_id']} with score {top_candidate['score']}")
        return top_candidate

def run_swarm_demo():
    print("\n" + "=" * 50)
    print("🚀 PARALLEL SWARM NETWORKS (MAP-REDUCE)")
    print("=" * 50)
    
    num_documents = 10
    logging.info(f"\n▶️ [TASK]: Analyze {num_documents} documents.")
    logging.info("   🚀 [ORCHESTRATOR]: Fanning out to 10 parallel agents...")
    
    worker = WorkerAgent()
    synthesizer = SynthesizerAgent()
    
    start_time = time.time()
    results = []
    
    # [ENTERPRISE COMPONENT]: ThreadPoolExecutor for Parallel Agent Execution
    with ThreadPoolExecutor(max_workers=10) as executor:
        # Submit all tasks simultaneously
        futures = [executor.submit(worker.analyze_document, i) for i in range(1, num_documents + 1)]
        
        # Gather results as they complete
        for future in as_completed(futures):
            res = future.result()
            logging.info(f"      ✅ [WORKER]: Finished Doc {res['doc_id']} -> Score {res['score']}")
            results.append(res)
            
    # Reduce
    synthesizer.synthesize(results)
    
    duration = time.time() - start_time
    logging.info(f"\n⏱️ [PERFORMANCE]: Swarm completed 10 tasks in {duration:.2f} seconds.")

    print("\n" + "=" * 50)
    print("📈 ARCHITECTURE TAKEAWAY")
    print("=" * 50)
    print("Sequential agent loops are slow. If tasks are independent (like")
    print("reading 100 different resumes), use the Map-Reduce pattern. Spawn")
    print("100 isolated agents simultaneously using ThreadPools or Asyncio, and")
    print("feed their outputs into a single Synthesizer Agent. (Just beware of")
    print("API Rate Limits when fanning out!)")

if __name__ == "__main__":
    print("\n=== TOPIC 16-09: PARALLEL SWARMS ===\n")
    run_swarm_demo()
