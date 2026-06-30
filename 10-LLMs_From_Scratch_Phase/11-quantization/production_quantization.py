import logging
import torch

# --- PREREQUISITES ---
# (We simulate Naive Linear Quantization from FP32 to INT8)

logging.basicConfig(level=logging.INFO, format='%(message)s')

def simulate_int8_quantization(fp32_tensor: torch.Tensor):
    """
    Quantizes a floating point tensor (32-bit float, e.g., 0.1532) 
    into an 8-bit integer tensor (INT8, range -128 to 127).
    This cuts memory usage by 75%, allowing models to fit on consumer GPUs.
    """
    # .tolist() is just converting the matrix to a standard JS-style Array for printing
    logging.info(f"▶️ [ORIGINAL FP32 TENSOR]: {fp32_tensor.tolist()}")
    
    # 1. Find the absolute maximum value to determine the scale
    # .abs().max() finds the largest number regardless of negative/positive sign.
    max_val = fp32_tensor.abs().max()
    
    # INT8 range is -128 to 127.
    # We map the largest value in our matrix (max_val) exactly to 127.
    # Everything else scales down proportionally.
    scale = 127.0 / max_val
    logging.info(f"   > Calculated Scale Factor: {scale.item():.4f}")
    
    # 2. Quantize: Multiply by scale and round to nearest integer
    # torch.round() (JS: Math.round()) ensures we don't have decimals anymore.
    # .to(torch.int8) forces the computer to allocate only 8 bits in memory instead of 32 bits.
    quantized_tensor = torch.round(fp32_tensor * scale).to(torch.int8)
    logging.info(f"▶️ [QUANTIZED INT8 TENSOR]: {quantized_tensor.tolist()}")
    
    # 3. De-Quantize: Divide by scale to get back to floats
    # When the GPU actually does the math during inference, it quickly converts it back to a float on the fly.
    dequantized_tensor = (quantized_tensor.float() / scale)
    logging.info(f"▶️ [DE-QUANTIZED TENSOR]: {dequantized_tensor.tolist()}")
    
    # 4. Calculate Precision Loss
    # Because we rounded to whole numbers in step 2, we lost a tiny bit of precision.
    # The average difference between the original and de-quantized tensor is the "Loss".
    error = torch.abs(fp32_tensor - dequantized_tensor).mean()
    logging.info(f"\n✅ [PRECISION LOSS]: Average error of {error.item():.4f}")
    
    return quantized_tensor, scale

def run_quantization_demo():
    print("\n" + "=" * 50)
    print("🚀 QUANTIZATION (FP32 -> INT8)")
    print("=" * 50)
    
    # Simulate a layer of weights (e.g., in a neural network)
    # This is an array of floating point numbers (FP32)
    weights = torch.tensor([0.1532, -0.9234, 1.4501, 0.0031, -0.4444])
    
    simulate_int8_quantization(weights)
    
    print("\n" + "=" * 50)
    print("📈 ARCHITECTURE TAKEAWAY")
    print("=" * 50)
    print("To run a 70B parameter model on consumer hardware, you must compress it.")
    print("Quantization (e.g., GGUF, AWQ, GPTQ) converts memory-heavy 16-bit floats")
    print("into 4-bit or 8-bit integers. As demonstrated, De-quantizing the integers")
    print("back to floats results in slight precision loss (rounding errors). However,")
    print("modern LLMs are surprisingly robust, and an INT8 model is often")
    print("indistinguishable from a pure FP16 model, while using half the RAM.")

if __name__ == "__main__":
    print("\n=== TOPIC 10-11: QUANTIZATION ===\n")
    run_quantization_demo()
