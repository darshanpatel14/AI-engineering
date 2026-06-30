import logging
import time
import threading

# --- PREREQUISITES ---
# (We simulate MCP Async Tasks and Progress Notifications)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class SimulatedClient:
    def receive_notification(self, payload: dict):
        if payload["type"] == "progress":
            logging.info(f"   📥 [CLIENT NOTIFIED]: Job {payload['job_id']} is {payload['progress']}% complete.")
        elif payload["type"] == "complete":
            logging.info(f"   📥 [CLIENT NOTIFIED]: Job {payload['job_id']} FINISHED! Result: {payload['result']}")

class SimulatedServer:
    def __init__(self, client: SimulatedClient):
        self.client = client
        
    def handle_tool_call(self, tool_name: str):
        if tool_name == "train_model":
            job_id = "JOB_9942"
            logging.info(f"   🖥️ [SERVER]: Accepted long-running task. Returning Job ID {job_id} instantly.")
            
            # Spin up a background thread so we don't block the connection!
            t = threading.Thread(target=self._run_background_job, args=(job_id,))
            t.start()
            
            # Return immediately to the LLM
            return {"status": "processing", "job_id": job_id}
            
    def _run_background_job(self, job_id: str):
        """Simulates a task that takes a long time."""
        for i in range(1, 4):
            time.sleep(1) # Processing...
            # Send progress update to client
            self.client.receive_notification({
                "type": "progress", "job_id": job_id, "progress": i * 33
            })
            
        # Send completion
        self.client.receive_notification({
            "type": "complete", "job_id": job_id, "result": "Model accuracy 95%"
        })

def run_async_mcp_demo():
    print("\n" + "=" * 50)
    print("🚀 MCP ASYNC TASKS (NON-BLOCKING TOOLS)")
    print("=" * 50)
    
    client = SimulatedClient()
    server = SimulatedServer(client)
    
    logging.info("▶️ [USER]: 'Please train the machine learning model.'")
    logging.info("▶️ [LLM]: Calling 'train_model' tool...")
    
    # 1. Synchronous Return
    sync_response = server.handle_tool_call("train_model")
    logging.info(f"   🧠 [LLM]: The server replied instantly: {sync_response}")
    logging.info("   🧠 [LLM]: 'I have started the training. I will let you know when it finishes.'\n")
    
    # 2. Wait for background task to finish (Simulating time passing)
    time.sleep(4)

    print("\n" + "=" * 50)
    print("📈 ENGINEERING TAKEAWAY")
    print("=" * 50)
    print("AI Agents are essentially web servers. If a Tool blocks the main thread")
    print("for 3 hours, the Agent crashes. You must build long-running MCP Tools")
    print("using the Async Job Pattern. Return a Job ID instantly, process the data")
    print("in a background worker (like Redis/Celery), and push progress notifications")
    print("back to the Client so the LLM can keep the user updated.")

if __name__ == "__main__":
    print("\n=== TOPIC 13-13: MCP ASYNC TASKS ===\n")
    run_async_mcp_demo()
