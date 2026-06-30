import logging
import threading # Used for running code concurrently in the background (Like Web Workers / Promises in JS)
import time
import random

# --- PREREQUISITES ---
# (We simulate Hogwild! lock-free memory updates vs Standard locked updates)

logging.basicConfig(level=logging.INFO, format='%(message)s')

class MemoryBank:
    def __init__(self):
        # A sparse vector representing weights or KV cache memory
        # Python `[0] * 1000` creates an array of 1000 zeros (JS: `new Array(1000).fill(0)`)
        self.data = [0] * 1000 
        
        # A Thread Lock (Mutex). When one thread holds this, all other threads MUST WAIT.
        self.lock = threading.Lock()

def worker_locked(mem_bank: MemoryBank, iterations: int):
    """Simulates traditional safe (but slow) memory updates."""
    # Python `_` means we don't care about the index number in the loop
    for _ in range(iterations):
        idx = random.randint(0, 999) # Pick a random memory address (JS: `Math.floor(Math.random() * 1000)`)
        
        # MUST WAIT FOR LOCK: `with` statement automatically acquires and releases the lock
        with mem_bank.lock:
            val = mem_bank.data[idx]
            time.sleep(0.0001) # Simulate math calculation
            mem_bank.data[idx] = val + 1

def worker_hogwild(mem_bank: MemoryBank, iterations: int):
    """Simulates Hogwild! lock-free memory updates."""
    for _ in range(iterations):
        idx = random.randint(0, 999)
        
        # NO LOCKS! Race conditions are ignored. 
        # (If Thread A and Thread B try to update index 5 at the exact same millisecond, one will overwrite the other's math. This is Data Corruption!)
        val = mem_bank.data[idx]
        time.sleep(0.0001) # Simulate math
        mem_bank.data[idx] = val + 1

def run_hogwild_demo():
    print("\n" + "=" * 50)
    print("🚀 ASYNC HOGWILD INFERENCE (LOCK-FREE)")
    print("=" * 50)
    
    iterations = 500
    num_threads = 10
    
    # 1. Locked (Safe) Run
    safe_bank = MemoryBank()
    threads = []
    
    logging.info("\n▶️ [SCENARIO A: LOCKED THREADS (Safe but Slow)]")
    start = time.time()
    
    # Spawn 10 threads (Like firing off 10 async functions in JS)
    for _ in range(num_threads):
        t = threading.Thread(target=worker_locked, args=(safe_bank, iterations))
        threads.append(t)
        t.start()
        
    # Wait for all threads to finish (JS: `await Promise.all(threads)`)
    for t in threads:
        t.join()
    
    locked_duration = time.time() - start
    logging.info(f"   Time taken: {locked_duration:.4f}s")
    # `sum(array)` adds up all numbers in the array (JS: `array.reduce((a,b) => a+b, 0)`)
    logging.info(f"   Total operations recorded: {sum(safe_bank.data)}") # Will be exactly 5000 (Safe)
    
    # 2. Hogwild (Lock-Free) Run
    hogwild_bank = MemoryBank()
    threads = []
    
    logging.info("\n▶️ [SCENARIO B: HOGWILD THREADS (Lock-Free Fast)]")
    start = time.time()
    for _ in range(num_threads):
        t = threading.Thread(target=worker_hogwild, args=(hogwild_bank, iterations))
        threads.append(t)
        t.start()
        
    for t in threads:
        t.join()
        
    hogwild_duration = time.time() - start
    total_ops = sum(hogwild_bank.data) 
    # Because there were no locks, sometimes threads overwrote each other. It won't equal exactly 5000.
    collision_loss = ((5000 - total_ops) / 5000) * 100
    
    logging.info(f"   Time taken: {hogwild_duration:.4f}s (Massive Speedup!)")
    logging.info(f"   Total operations recorded: {total_ops}")
    logging.info(f"   Data corrupted due to collisions: {collision_loss:.2f}%")

    print("\n" + "=" * 50)
    print("📈 ARCHITECTURE TAKEAWAY")
    print("=" * 50)
    print("In massively sparse models (like MoE), thread locks create terrible")
    print("bottlenecks during high-throughput inference. The Hogwild algorithm")
    print("proves that if data is sparse enough, you can remove all thread locks.")
    print("Threads will occasionally overwrite each other (race conditions), but")
    print("the AI model treats this as minor noise. The resulting speedup is")
    print("well worth the <1% mathematical error.")

if __name__ == "__main__":
    print("\n=== TOPIC 10-22: HOGWILD INFERENCE ===\n")
    run_hogwild_demo()
