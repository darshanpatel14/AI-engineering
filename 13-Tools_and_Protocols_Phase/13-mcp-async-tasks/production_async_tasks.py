import logging
import time
import threading

# --- PREREQUISITES ---
# (We simulate the MCP Progress and Cancellation logic)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class AsyncMCPServer:
    """An MCP Server capable of long-running tasks and progress streaming."""
    
    def __init__(self):
        self.active_tasks = {}
        
    def emit_progress(self, token: str, progress: float, total: float):
        """Simulates sending the `$/progress` JSON-RPC notification to the Client."""
        percentage = (progress / total) * 100
        logging.info(f"   📊 [SERVER NOTIFY]: Task {token} Progress: {percentage:.0f}%")

    def _long_running_worker(self, token: str):
        """The background thread that does the heavy lifting."""
        total_steps = 5
        for step in range(1, total_steps + 1):
            # 1. Check if the Client cancelled the task before doing the next step
            if not self.active_tasks.get(token, False):
                logging.warning(f"   🚨 [SERVER WORKER]: Task {token} was CANCELLED by Client. Halting execution.")
                return
                
            # 2. Do heavy work
            time.sleep(1.0) 
            
            # 3. Emit progress back to Client
            self.emit_progress(token, step, total_steps)
            
        logging.info(f"   ✅ [SERVER WORKER]: Task {token} completed successfully.")

    def tool_train_model(self, progressToken: str):
        """The Tool entrypoint called by the Client."""
        logging.info(f"\n   ⚙️ [SERVER TOOL]: Starting long-running task with token '{progressToken}'")
        
        self.active_tasks[progressToken] = True
        
        # Fire and forget. Don't block the JSON-RPC response!
        thread = threading.Thread(target=self._long_running_worker, args=(progressToken,))
        thread.start()
        
        return "Task started in background. Monitor progress notifications."
        
    def handle_cancellation(self, token: str):
        """Handles the `notifications/cancelled` event from the Client."""
        logging.info(f"\n   🛑 [SERVER MESSAGE]: Received CANCELLATION notice for token '{token}'")
        self.active_tasks[token] = False


def run_async_tasks_demo():
    """Demonstrates Progress Notifications and Cancellation."""
    
    print("\n" + "=" * 50)
    print("🚀 MCP ASYNC TASKS & PROGRESS")
    print("=" * 50)
    
    server = AsyncMCPServer()
    
    # -----------------------------------------------------
    # SCENARIO: User cancels midway
    # -----------------------------------------------------
    logging.info("\n▶️ [CLIENT]: User asks Agent to train a model.")
    token = "job_999"
    
    # The Client passes the token
    server.tool_train_model(progressToken=token)
    
    # Wait for a few seconds to let progress happen
    time.sleep(2.5)
    
    # The user gets bored and clicks the "Stop Generating" button in the UI
    logging.info("\n▶️ [CLIENT UI]: User clicked 'Cancel'. Broadcasting cancellation to Server...")
    server.handle_cancellation(token)
    
    # Wait to prove the worker actually stopped
    time.sleep(2.0)
    
    print("\n" + "=" * 50)
    print("📈 ARCHITECTURE TAKEAWAY")
    print("=" * 50)
    print("For tools that take longer than 30 seconds, never block the HTTP response.")
    print("Use background threads, emit progress tokens, and ALWAYS listen for")
    print("Client cancellations to prevent massive cloud billing leaks.")

if __name__ == "__main__":
    print("\n=== TOPIC 13-13: MCP ASYNC TASKS ===\n")
    run_async_tasks_demo()
