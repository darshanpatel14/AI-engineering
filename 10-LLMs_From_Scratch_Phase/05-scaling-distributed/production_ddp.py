import logging
import torch

# --- PREREQUISITES ---
# (We simulate the All-Reduce gradient syncing of Distributed Data Parallelism)

logging.basicConfig(level=logging.INFO, format='%(message)s')

def simulate_ddp_all_reduce():
    print("\n" + "=" * 50)
    print("🚀 DISTRIBUTED TRAINING (DDP ALL-REDUCE)")
    print("=" * 50)
    
    # 1. Simulate 4 GPUs computing gradients on DIFFERENT batches of data
    # A "Gradient" is just a math number telling the model how to adjust a weight (e.g., "increase by 0.1")
    # `torch.tensor([0.1])` creates a 1D Array containing the number 0.1 (Like JS: `[0.1]`)
    grad_gpu_0 = torch.tensor([0.1])
    grad_gpu_1 = torch.tensor([0.2])
    grad_gpu_2 = torch.tensor([-0.1])
    grad_gpu_3 = torch.tensor([0.6])
    
    logging.info(f"▶️ [LOCAL GRADIENTS]:")
    # `.item()` extracts the raw Number from the PyTorch Tensor object
    # `:.2f` formats the float to 2 decimal places (JS Equivalent: `Number(val).toFixed(2)`)
    logging.info(f"   GPU 0: {grad_gpu_0.item():.2f}")
    logging.info(f"   GPU 1: {grad_gpu_1.item():.2f}")
    logging.info(f"   GPU 2: {grad_gpu_2.item():.2f}")
    logging.info(f"   GPU 3: {grad_gpu_3.item():.2f}")
    
    # 2. The NCCL All-Reduce Operation
    # In PyTorch DDP, the GPUs communicate over the network (using Nvidia's NCCL library)
    # to sum and average their gradients before anyone takes a step.
    # Why? Because if GPU 0 updates based on `0.1` and GPU 3 updates based on `0.6`, 
    # they will have different weights! We must average them so they stay identical.
    
    logging.info("\n   🔄 [NETWORK SYNC]: Executing NCCL All-Reduce...")
    
    # PyTorch lets you do math directly on tensors. 
    # In JS, you'd have to loop: `let total = arr0[0] + arr1[0]...`
    # In Python/PyTorch, you just use `+` and it adds the arrays mathematically.
    total_grad = grad_gpu_0 + grad_gpu_1 + grad_gpu_2 + grad_gpu_3
    
    # Divide the total array by 4.0 (Averages the gradients)
    avg_grad = total_grad / 4.0
    
    # 3. All GPUs receive the exact same average gradient
    logging.info(f"\n✅ [GLOBAL GRADIENT]: {avg_grad.item():.2f}")
    
    logging.info("\n▶️ [OPTIMIZER STEP]:")
    logging.info(f"   GPU 0 updates weights using: {avg_grad.item():.2f}")
    logging.info(f"   GPU 1 updates weights using: {avg_grad.item():.2f}")
    logging.info(f"   GPU 2 updates weights using: {avg_grad.item():.2f}")
    logging.info(f"   GPU 3 updates weights using: {avg_grad.item():.2f}")
    
    print("\n" + "=" * 50)
    print("📈 ARCHITECTURE TAKEAWAY")
    print("=" * 50)
    print("In Distributed Data Parallelism (DDP), the model is duplicated across")
    print("all GPUs. They each train on a different slice of data. Because they")
    print("saw different data, they calculate different gradients. If they updated")
    print("their weights independently, the models would drift apart. They MUST")
    print("sync (All-Reduce) their gradients over the network to ensure every")
    print("GPU takes the exact same optimizer step.")

if __name__ == "__main__":
    print("\n=== TOPIC 10-05: DISTRIBUTED DDP ===\n")
    simulate_ddp_all_reduce()
