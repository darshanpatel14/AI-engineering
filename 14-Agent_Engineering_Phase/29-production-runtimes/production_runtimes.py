import logging
import time
import threading
import uuid

# --- PREREQUISITES ---
# (We simulate deploying an Agent to a Production Runtime using Queues)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class SimulatedRedisQueue:
    def __init__(self):
        self.queue = []
        self.status_db = {}
        
    def enqueue(self, task_payload: str):
        task_id = str(uuid.uuid4())[:8]
        self.queue.append({"id": task_id, "payload": task_payload})
        self.status_db[task_id] = "Queued"
        return task_id
        
    def get_status(self, task_id: str):
        return self.status_db.get(task_id, "Unknown")

class BackgroundWorker:
    def __init__(self, queue: SimulatedRedisQueue):
        self.q = queue
        
    def run_agent_loop_in_background(self):
        """Simulates a slow, 60-second LLM processing loop."""
        while True:
            if len(self.q.queue) > 0:
                task = self.q.queue.pop(0)
                task_id = task["id"]
                
                logging.info(f"\n   ⚙️ [WORKER]: Picked up Task {task_id}. Starting slow Agent Loop...")
                self.q.status_db[task_id] = "Processing (Thinking...)"
                
                # Simulate the slow LLM API calls
                time.sleep(2) 
                
                logging.info(f"   ⚙️ [WORKER]: Finished Task {task_id}.")
                self.q.status_db[task_id] = "Completed: 42"
            time.sleep(0.5)

def run_production_runtime_demo():
    print("\n" + "=" * 50)
    print("🚀 PRODUCTION RUNTIMES (ASYNC QUEUES)")
    print("=" * 50)
    
    redis_q = SimulatedRedisQueue()
    
    # Boot up the background worker (like a Celery or BullMQ worker)
    worker_thread = threading.Thread(target=BackgroundWorker(redis_q).run_agent_loop_in_background, daemon=True)
    worker_thread.start()
    
    # --- SIMULATE FAST HTTP API ---
    logging.info("▶️ [USER/FRONTEND]: HTTP POST /api/run-agent")
    
    # The API does NOT wait for the agent. It just queues it and returns instantly.
    task_id = redis_q.enqueue("Calculate life meaning")
    logging.info(f"   ✅ [API]: HTTP 202 Accepted. Task ID: {task_id}")
    
    # --- SIMULATE POLLING / SSE ---
    for _ in range(4):
        status = redis_q.get_status(task_id)
        logging.info(f"   🔄 [FRONTEND POLLING]: Status is -> {status}")
        time.sleep(1)

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("Never run Agent loops inside a synchronous HTTP request handler (like")
    print("an Express.js router). LLMs are too slow and will cause load balancers")
    print("to timeout (504 Error). You must use an Async Task Queue. The HTTP route")
    print("instantly returns a Task ID, and a background worker runs the LLM loop,")
    print("publishing status updates to the frontend via WebSockets or polling.")

if __name__ == "__main__":
    print("\n=== TOPIC 14-29: PRODUCTION RUNTIMES ===\n")
    run_production_runtime_demo()
