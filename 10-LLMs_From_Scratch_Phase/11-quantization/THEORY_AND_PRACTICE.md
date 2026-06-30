# Topic 11: Quantization

## 1. High-Level Theory: Shrinking the Model
A standard LLM weight is a 32-bit Float (FP32) or 16-bit Float (FP16/BF16).
A 7 Billion parameter model in FP16 takes ~14 GB of RAM. Most consumer GPUs only have 8-12 GB. To run it locally (or cheaply in the cloud), you must compress the model.

This is **Quantization**. You map the high-precision 16-bit numbers to low-precision 8-bit (INT8) or 4-bit (INT4) integers.
- **INT8:** Cuts memory usage by 50%. Almost zero degradation in model intelligence.
- **INT4:** Cuts memory usage by 75%. (7B model now fits in ~4 GB of RAM!). Slight degradation, but highly usable.

### PTQ vs QAT
1. **PTQ (Post-Training Quantization):** You take a fully trained FP16 model and just round the numbers down to INT4. Fast, easy, but can cause accuracy loss if there are "outlier" weights.
2. **QAT (Quantization-Aware Training):** During training, you simulate the effects of INT4 rounding in the forward pass. The model *learns* to work around the lost precision. Slower, but results in much smarter compressed models.

## 2. Industry Frameworks: BitsAndBytes, GGUF, AWQ
- **BitsAndBytes:** HuggingFace's go-to library for on-the-fly 8-bit and 4-bit loading (`load_in_4bit=True`).
- **GGUF / Llama.cpp:** The absolute standard for running quantized models on MacBooks (Apple Silicon) or CPU-only servers. Models are pre-quantized into `.gguf` files.
- **AWQ / GPTQ:** Advanced quantization algorithms that specifically protect "salient" (important) outlier weights from being heavily compressed, preserving much more accuracy than naive rounding.

## 3. The Worst-Case Scenarios 🚩

> [!CAUTION]
> **The Outlier Destruction (Brain Damage)**
> In LLMs, a tiny percentage of weights (the "Outliers") are incredibly large and hold massive importance for the model's reasoning. If you use a naive linear INT4 quantization, these massive outliers get crushed, and the model instantly becomes stupid (it hallucinates constantly).
> **Production Fix:** Never use naive rounding for LLMs. You must use algorithms like **AWQ (Activation-Aware Weight Quantization)** which detects which weights are processing the most data, keeps those specific weights in FP16, and only quantizes the "unimportant" weights to INT4.

## 4. Practice Lab
The `production_quantization.py` file demonstrates a simple naive Linear Quantization mapping an array of FP32 floats into an INT8 range (-128 to 127), and then De-quantizing them back to show the inherent precision loss.
