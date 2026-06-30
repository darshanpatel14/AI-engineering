# Topic 05: Scaling & Distributed Training

## 1. High-Level Theory: The GPU Memory Wall
A 70 Billion parameter model (like Llama 3 70B) requires ~140 GB of VRAM just to store its FP16 weights. 
During training, you also need VRAM for Gradients, Optimizer States (Adam uses 2x the weights size), and Activations. In total, training a 70B model requires roughly **1 Terabyte of VRAM**.
The largest H100 GPU only has 80 GB of VRAM.

Therefore, you **cannot** train a modern LLM on a single GPU. You must use **Distributed Training**.

### The 3 Types of Parallelism (3D Parallelism)
1. **Data Parallelism (DDP):** The model fits on 1 GPU, but you copy it to 8 GPUs. You slice your data into 8 batches. Each GPU trains on a different batch, computes gradients, and then they all `All-Reduce` (sync) their gradients before updating the weights.
2. **Tensor Parallelism (TP):** The model is too big for 1 GPU. You slice the *actual matrix multiplication* horizontally. GPU 0 computes the top half of the matrix; GPU 1 computes the bottom half. They sync their outputs instantly. (Requires NVLink, incredibly high bandwidth).
3. **Pipeline Parallelism (PP):** GPU 0 holds Layers 1-10. GPU 1 holds Layers 11-20. GPU 0 does the math, sends the activation to GPU 1, and so on. (Slower, introduces "pipeline bubbles").

## 2. Industry Frameworks: DeepSpeed & FSDP
- **FSDP (Fully Sharded Data Parallelism):** Built into PyTorch. It shards the model weights, gradients, and optimizer states across all GPUs, only gathering them temporarily when a specific GPU needs them for the forward/backward pass. (Equivalent to DeepSpeed ZeRO-3).
- **DeepSpeed / Megatron-LM:** The Microsoft/Nvidia frameworks used to orchestrate massive 10,000+ GPU clusters using 3D Parallelism.

## 3. The Worst-Case Scenarios 🚩

> [!CAUTION]
> **The Straggler Node (Network Bottleneck)**
> In DDP or FSDP, every GPU must wait for *every other GPU* to finish computing before they can sync gradients (`All-Reduce`). If you have 1,024 GPUs, and GPU #402 has a slightly overheating PCIe bus causing a 50ms delay, the entire 1,024 GPU cluster sits idle for 50ms waiting for #402.
> **Production Fix:** Enterprise clusters use InfiniBand networking and perform intense "Topology Mapping" to ensure GPUs communicating the most are physically adjacent on the server rack to minimize latency.

## 4. Practice Lab
The `production_ddp.py` file demonstrates the core concept of PyTorch Distributed Data Parallelism (DDP), showing how multiple processes compute local gradients and then `All-Reduce` them into a single global gradient.
