import logging
import time
import asyncio
import random

# --- PREREQUISITES ---
# (Simulating Map-Reduce Parallel Swarms with Jitter)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class WorkerAgent:
    def __init__(self, agent_id: int):
        self.agent_id = agent_id
        
    async def process_chunk(self, chunk: str):
        # Apply Jitter to prevent API Rate Limits (429)
        jitter = random.uniform(0.1, 0.5)
        await asyncio.sleep(jitter)
        
        logging.info(f"   ⚙️ [AGENT {self.agent_id}]: Processed {chunk}")
        return f"Summary of {chunk}"

class ReducerAgent:
    def summarize(self, mapped_results: list):
        logging.info("\n   📊 [REDUCER AGENT]: Gathering all parallel results...")
        time.sleep(1)
        return f"Final Document containing {len(mapped_results)} processed chunks."

async def run_parallel_demo():
    print("\n" + "=" * 50)
    print("🚀 PARALLEL SWARM NETWORKS (MAP-REDUCE)")
    print("=" * 50)
    
    data_chunks = ["PR_1", "PR_2", "PR_3", "PR_4", "PR_5"]
    
    # 1. MAP PHASE (Scatter)
    logging.info("▶️ [SCATTER]: Booting 5 Parallel Agents...")
    
    tasks = []
    for i, chunk in enumerate(data_chunks):
        agent = WorkerAgent(agent_id=i+1)
        # We start the tasks concurrently, not sequentially!
        tasks.append(agent.process_chunk(chunk))
        
    mapped_results = await asyncio.gather(*tasks)
    
    # 2. REDUCE PHASE (Gather)
    logging.info("\n▶️ [GATHER]: Passing data to the Reducer...")
    reducer = ReducerAgent()
    final_output = reducer.summarize(mapped_results)
    
    logging.info(f"   ✅ {final_output}")

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("Do not force Agents to process large lists sequentially in a `for` loop.")
    print("Use `asyncio.gather` (Python) or `Promise.all` (JS) to spin up identical")
    print("Agents in parallel (The Map phase), and then feed their outputs into a")
    print("single Manager agent (The Reduce phase). Remember to implement Jitter")
    print("to protect against 429 Rate Limits.")

if __name__ == "__main__":
    print("\n=== TOPIC 16-09: PARALLEL SWARMS ===\n")
    asyncio.run(run_parallel_demo())
