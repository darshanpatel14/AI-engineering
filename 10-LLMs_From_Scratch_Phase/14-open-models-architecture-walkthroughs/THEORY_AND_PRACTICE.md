# Topic 14: Open Models (Architecture Walkthroughs)

## 1. High-Level Theory: Reading the Blueprints
Every month, a new SOTA open-weight model is released (Llama, Mistral, DeepSeek, Qwen). While they are all fundamentally Transformers (Topic 4), they each introduce slight architectural tweaks to improve speed, memory, or reasoning.

If you are an AI Engineer, you must know how to read these architectures to know which model fits your production constraints.

### The Big Three Architectures
1. **Llama 3 (Meta): GQA & RoPE**
   - **GQA (Grouped-Query Attention):** Standard attention has 1 Key/Value head for every Query head. This uses massive VRAM for the KV Cache. Llama uses GQA (sharing 1 KV head across 8 Query heads), shrinking KV Cache VRAM by 8x.
   - **RoPE (Rotary Positional Embeddings):** Instead of absolute positions (Word 1, Word 2), Llama rotates vectors in a complex plane to encode *relative* distance, allowing it to extrapolate to longer context windows.
2. **Mistral / Mixtral (Mistral AI): MoE**
   - **MoE (Mixture of Experts):** Instead of one massive MLP layer, Mixtral has 8 smaller MLPs ("Experts"). A Router network sends each token to only 2 of the 8 experts. A 47B parameter model only runs 12B parameters of compute per token. Massive speedup.
3. **DeepSeek (DeepSeek AI): MLA**
   - **MLA (Multi-head Latent Attention):** Radically compresses the KV cache into a tiny latent vector, solving the VRAM bottleneck entirely, allowing for massive batch sizes during inference.

## 2. Industry Frameworks: HuggingFace `config.json`
When you download a model from HuggingFace, look at the `config.json` file. It explicitly lists the architecture choices: `num_key_value_heads` (if less than `num_attention_heads`, it's using GQA), `rope_theta`, and `architectures`.

## 3. The Worst-Case Scenarios 🚩

> [!CAUTION]
> **The MoE RAM Illusion**
> A Junior Engineer sees that Mixtral 8x7B only uses "12B active parameters per token". They try to load it onto a 16GB GPU, assuming it will fit because 12B parameters < 16GB. 
> The GPU crashes instantly with an OOM error.
> **Production Fix:** MoE models are *Compute-Efficient*, but they are NOT *Memory-Efficient*. Even though the router only uses 2 experts per token, ALL 8 experts (47B parameters) must be loaded into VRAM simultaneously. You need massive VRAM to host an MoE, even if it runs fast.

## 4. Practice Lab
The `production_architecture.py` file demonstrates how a Router in a Mixture of Experts (MoE) model dynamically routes tokens to specific expert networks, achieving sparse compute.
