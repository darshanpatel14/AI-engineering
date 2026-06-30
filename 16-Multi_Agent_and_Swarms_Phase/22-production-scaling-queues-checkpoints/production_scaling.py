import logging
import time

# --- PREREQUISITES ---
# (Simulating Production Scaling: Queues, Checkpoints, and DLQs)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class Database:
    def __init__(self):
        self.checkpoints = {}
        self.dead_letter_queue = []
        
    def save_checkpoint(self, task_id: str, state: str):
        logging.info(f"   💾 [DB]: Checkpoint saved for Task {task_id}: '{state}'")
        self.checkpoints[task_id] = state

class AgentWorker:
    def __init__(self, db: Database):
        self.db = db
        
    def process_task(self, task_id: str, payload: str):
        logging.info(f"\n   ⚙️ [WORKER]: Picked up Task {task_id} from Queue.")
        retries = 0
        
        while retries < 3:
            try:
                # Step 1
                state = "Step 1 Complete"
                self.db.save_checkpoint(task_id, state)
                
                # Step 2: The Poison Pill
                if "crash" in payload:
                    logging.error("   💥 [WORKER]: Fatal Exception! Code crashed.")
                    raise ValueError("Poison Pill Detected")
                    
                # Success
                state = "Step 2 Complete. Done."
                self.db.save_checkpoint(task_id, state)
                logging.info(f"   ✅ [WORKER]: Task {task_id} finished successfully.")
                return True
                
            except Exception:
                retries += 1
                logging.warning(f"   🔁 [QUEUE]: Task failed. Retry {retries}/3.")
                time.sleep(0.5)
                
        # If we fail 3 times, route to Dead Letter Queue
        logging.critical(f"   🚨 [DLQ]: Task {task_id} failed 3 times. Moving to Dead Letter Queue.")
        self.db.dead_letter_queue.append(task_id)
        return False

def run_scaling_demo():
    print("\n" + "=" * 50)
    print("🚀 PRODUCTION SCALING (QUEUES & DLQs)")
    print("=" * 50)
    
    db = Database()
    worker = AgentWorker(db)
    
    # Task 1: Healthy
    logging.info("▶️ [SCENARIO 1: Healthy Task]")
    worker.process_task("TASK_001", "Process user data.")
    
    print("")
    
    # Task 2: Poison Pill
    logging.info("▶️ [SCENARIO 2: The Poison Pill]")
    worker.process_task("TASK_002", "Please crash the system.")
    
    logging.info(f"\n   📊 [SYSTEM STATUS]: DLQ contains {len(db.dead_letter_queue)} failed tasks awaiting human review.")

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("You cannot run Swarms sequentially in a web server request. You must")
    print("use an asynchronous Message Queue (SQS/RabbitMQ). As the Agents execute,")
    print("you must save their state to a DB (Checkpoints) so they can survive server")
    print("crashes. Crucially, you must implement a Dead Letter Queue (DLQ) to catch")
    print("'Poison Pills'—tasks that perpetually crash—so they don't clog your workers.")

if __name__ == "__main__":
    print("\n=== TOPIC 16-22: SCALING & QUEUES ===\n")
    run_scaling_demo()
