# Topic 18: Multi-Token Prediction (MTP)

## 1. High-Level Theory: Breaking the Autoregressive Bottleneck
Traditional LLMs are strictly **Autoregressive**. They generate text exactly one token at a time.
`predict(T1) -> predict(T2) -> predict(T3)`.
This sequential process is the primary bottleneck for inference speed. 

**Multi-Token Prediction (MTP)** is a massive architectural shift (heavily popularized in late 2024 / 2025 by models like Llama 3 and DeepSeek).
Instead of the model having one Language Modeling Head (which predicts Token N+1), the model has multiple heads.
- Head 1 predicts Token N+1.
- Head 2 predicts Token N+2.
- Head 3 predicts Token N+3.

During training, the model is penalized if *any* of the heads guess wrong.

### Why is this revolutionary?
1. **During Inference:** The model generates 2 or 3 tokens *simultaneously* in a single forward pass, doubling or tripling inference speed without needing a secondary Draft model (like Speculative Decoding).
2. **During Training:** MTP forces the model to learn better internal representations. Because the lower layers of the neural network have to support predicting 3 words into the future, the model is forced to 'plan ahead' grammatically, leading to higher benchmark scores.

## 2. Industry Frameworks: Llama 3 (Meta)
Meta's Llama 3 series heavily experimented with MTP during pre-training, proving that models trained to predict multiple tokens into the future develop vastly superior logic and coding capabilities compared to standard Next-Token prediction models.

## 3. The Worst-Case Scenarios 🚩

> [!CAUTION]
> **The MTP Divergence (Schizophrenic Output)**
> If Head 1 predicts "The", Head 2 predicts "cat", and Head 3 predicts "sat", everything is fine. But what if Head 1 predicts "The", Head 2 predicts "dog", and Head 3 predicts "sat"? If you blindly accept all three tokens, you get "The dog sat". But wait, Head 3's prediction ("sat") was mathematically based on the assumption that the preceding word was going to be "cat"! The grammar breaks down instantly.
> **Production Fix:** MTP requires a **Verification mechanism** (often merged with Speculative Decoding algorithms like Tree Attention). You must verify that Token N+2's probability distribution is still valid given the actual token chosen by Head N+1.

## 4. Practice Lab
The `production_mtp.py` file simulates the forward pass of a Multi-Token Prediction architecture, showing how multiple output heads generate a sequence simultaneously, bypassing the traditional autoregressive loop.
