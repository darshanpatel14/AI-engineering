import logging
import time

# --- PREREQUISITES ---
# (We simulate the scheduling of Pipeline Parallelism vs DualPipe/1F1B)

logging.basicConfig(level=logging.INFO, format='%(message)s')

def simulate_standard_pipeline(num_gpus: int, num_microbatches: int):
    """
    Simulates standard Pipeline Parallelism (PP).
    Data moves linearly: GPU 0 -> GPU 1 -> GPU 2.
    The GPUs at the end sit idle waiting for data (Pipeline Bubbles).
    """
    logging.info("\n▶️ [STANDARD PIPELINE PARALLELISM]")
    
    # Forward Pass
    for b in range(num_microbatches):
        for g in range(num_gpus):
            if g > 0:
                # `list(range(x, y))` creates an array `[x, x+1... y-1]`
                idle_gpus = list(range(g+1, num_gpus))
                logging.info(f"   [Time {b*num_gpus + g}] GPU {g} computing Forward Batch {b} (GPUs {idle_gpus} are IDLE/BUBBLE)")
            else:
                logging.info(f"   [Time {b*num_gpus + g}] GPU {g} computing Forward Batch {b}")
                
    # Backward Pass happens only after all forwards are done
    logging.info("   ... (Reverse for Backward Pass) ...")

def simulate_dualpipe_1f1b(num_gpus: int, num_microbatches: int):
    """
    Simulates DualPipe / 1F1B (One Forward, One Backward) Scheduling.
    Used by DeepSeek V3 to achieve zero-bubble efficiency.
    """
    logging.info("\n▶️ [DUALPIPE / 1F1B PARALLELISM]")
    
    # In a steady state, the cluster overlaps the Forward pass of one batch
    # with the Backward pass of an older batch, ensuring no GPU is ever idle.
    
    logging.info("   [Time T-SteadyState] OVERLAPPED COMPUTE:")
    logging.info(f"      GPU 0: Forward Pass (Batch 4)")
    logging.info(f"      GPU 1: Backward Pass (Batch 3)")
    logging.info(f"      GPU 2: Forward Pass (Batch 5)")
    logging.info(f"      GPU 3: Backward Pass (Batch 2)")
    
    logging.info("\n   ✅ Zero Pipeline Bubbles. 100% GPU Utilization.")

def run_pipeline_demo():
    print("\n" + "=" * 50)
    print("🚀 DUALPIPE (ZERO-BUBBLE SCHEDULING)")
    print("=" * 50)
    
    num_gpus = 4
    num_microbatches = 2
    
    simulate_standard_pipeline(num_gpus, num_microbatches)
    
    simulate_dualpipe_1f1b(num_gpus, num_microbatches)
    
    print("\n" + "=" * 50)
    print("📈 ARCHITECTURE TAKEAWAY")
    print("=" * 50)
    print("Standard Pipeline Parallelism (splitting layers across GPUs) is")
    print("highly inefficient because GPUs sit idle (Bubbles) waiting for the")
    print("previous GPU to finish its math. Advanced scheduling algorithms like")
    print("DualPipe (used in DeepSeek V3) interleave Forward and Backward passes")
    print("in opposite directions simultaneously, keeping all GPUs near 100%")
    print("utilization and drastically lowering cluster training costs.")

if __name__ == "__main__":
    print("\n=== TOPIC 10-19: DUALPIPE ===\n")
    run_pipeline_demo()
