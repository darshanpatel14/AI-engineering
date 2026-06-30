# Topic 03: Data Pipelines (PyTorch DataLoaders)

## 1. High-Level Theory: Feeding the Beast
If you are training an LLM on 10 Terabytes of text, you cannot load 10 Terabytes into RAM. You will instantly crash.
You need a highly optimized **Data Pipeline** that reads the text from the hard drive, tokenizes it, and feeds it to the GPU in small, manageable chunks called **Batches**.

### The Sliding Window (Autoregressive Training)
An LLM is trained to predict the *next* token.
If the sequence is: `[The, cat, sat, on, the, mat]`
- The Input (X) is: `[The, cat, sat, on, the]`
- The Target (Y) is: `[cat, sat, on, the, mat]`

The Data Pipeline must dynamically slice the massive text corpus into these overlapping `X` and `Y` windows, group them into batches, and ensure the GPU is never sitting idle waiting for the CPU to load data.

## 2. Industry Frameworks: PyTorch Dataset & DataLoader
- **`torch.utils.data.Dataset`:** Defines *how* to access a single item from your data (e.g., reading a specific line from a memory-mapped file).
- **`torch.utils.data.DataLoader`:** Takes the Dataset and handles the heavy lifting: batching, shuffling, and spawning multi-processing workers (using `num_workers=4`) to load data in parallel while the GPU is busy training.

## 3. The Worst-Case Scenarios 🚩

> [!CAUTION]
> **The CPU Bottleneck (GPU Starvation)**
> You rent a $40,000 H100 GPU cluster. You start training. You notice GPU utilization is at 15%. Why? Because your Python code is reading a JSON file row-by-row, running the tokenizer slowly, and the GPU is just sitting there waiting for the next batch of data. You are burning thousands of dollars an hour for the GPU to sleep.
> **Production Fix:** Data Pipelines must be perfectly optimized. Tokenization should happen *before* training (offline). The DataLoader should use `pin_memory=True` and multi-processing to stream pre-tokenized binary tensors directly into VRAM.

## 4. Practice Lab
The `production_dataloader.py` file demonstrates how to build a PyTorch Dataset and DataLoader that correctly slices a corpus of text into `X` (input) and `Y` (target) tensors for autoregressive next-token prediction.
