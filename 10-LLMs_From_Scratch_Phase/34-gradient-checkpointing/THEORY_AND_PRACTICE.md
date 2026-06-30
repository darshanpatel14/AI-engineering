# Topic 34: Gradient Checkpointing

## 1. High-Level Theory: Trading Compute for Memory
When training a Neural Network, you perform a **Forward Pass** (calculating the output) and a **Backward Pass** (calculating the gradients to update the weights).

During the Forward pass, the network calculates "Activations" at every single layer. 
To perform the Backward pass (Chain Rule calculus), the network *must* remember all of those Activations. 
If you are training a 70B parameter model with 100 layers, storing all those intermediate Activations requires massive amounts of VRAM. It is the leading cause of Out-Of-Memory (OOM) errors during training.

**Gradient Checkpointing** solves this by trading Compute for Memory.
Instead of saving the Activations for all 100 layers, you only save a "Checkpoint" at every 10th layer. 
- You save Layer 10, 20, 30, etc.
- You throw away the Activations for Layers 11-19.
- When the Backward pass reaches Layer 19, and realizes it doesn't have the Activations, it *re-calculates* the Forward pass from Checkpoint 10 up to 19 on the fly.

### The Trade-off
- **VRAM Usage:** Drops by 50-70%.
- **Compute Time:** Increases by ~20% (because you are re-calculating the forward pass).

## 2. Industry Frameworks: PyTorch `torch.utils.checkpoint`
- Gradient Checkpointing is natively built into PyTorch and HuggingFace.
- In HuggingFace Transformers, you simply call `model.gradient_checkpointing_enable()`.

## 3. The Worst-Case Scenarios 🚩

> [!CAUTION]
> **The Checkpoint Granularity Trap**
> If you checkpoint *every single layer*, you save zero memory and just add overhead. If you checkpoint *only the first layer*, you have to recalculate the entire 100-layer model during the backward pass, slowing training to a crawl.
> **Production Fix:** You must find the optimal Checkpoint Granularity. The industry standard is typically checkpointing the output of every single Transformer Block (attention + MLP). 

## 4. Practice Lab
The `production_checkpointing.py` file simulates the VRAM and Time trade-offs of Gradient Checkpointing, showing how discarding intermediate activations allows massive models to fit on consumer GPUs at the cost of slightly slower training speeds.
