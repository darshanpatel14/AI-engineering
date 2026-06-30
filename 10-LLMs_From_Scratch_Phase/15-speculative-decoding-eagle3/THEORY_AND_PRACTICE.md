# Topic 15: Speculative Decoding (EAGLE-3)

## 1. High-Level Theory: Predicting the Future to Save Time
We learned in Topic 12 that generation is heavily Memory Bandwidth Bound. It takes roughly the same amount of time to generate 1 token as it does to evaluate a batch of 5 tokens in parallel.

**Speculative Decoding** exploits this math:
1. You have a massive, slow, highly intelligent model (Target Model - 70B).
2. You use a tiny, lightning-fast, slightly dumb model (Draft Model - 1B).
3. The Draft Model quickly guesses the next 5 tokens: `[The, cat, sat, on, the]`
4. You pass these 5 tokens as a single batch to the massive Target Model.
5. The Target Model evaluates all 5 tokens *in parallel* (which takes the same time as evaluating 1 token).
6. It checks the Draft Model's math. If it agrees with the first 4 tokens, but disagrees on the 5th, it accepts 4 tokens and throws away the 5th. 
7. You just generated 4 tokens in the time it normally takes to generate 1.

### Advanced Architectures: EAGLE-3
Standard speculative decoding requires keeping a second (Draft) model in memory. 
Newer architectures like **EAGLE (Extrapolation Algorithm for Greater Language-model Efficiency)** and **Medusa** do not use a second model. Instead, they attach extra "heads" to the *same* base model. These extra heads are trained to predict 2, 3, or 4 tokens ahead based on the current hidden state, eliminating the memory overhead of a second model.

## 2. Industry Frameworks: vLLM Speculative Decoding
- Speculative decoding is now natively supported in vLLM. You simply pass `--speculative_model [tiny-model-id]` when starting the server.

## 3. The Worst-Case Scenarios 🚩

> [!CAUTION]
> **The Rejection Cascade (Wasted Compute)**
> Speculative Decoding only provides a speedup if the Draft model is accurate. If you use a draft model that is too dumb, it guesses `[The, dog, flew, into, space]`. The Target model evaluates it, disagrees on token 2 (`dog`), and rejects the rest of the batch. You just burned GPU compute evaluating 5 tokens, but only accepted 1. Your overall latency is now *worse* than if you hadn't used Speculative Decoding at all.
> **Production Fix:** The Draft model must have a high **Acceptance Rate** (typically > 60%). It must share the exact same vocabulary as the Target model, and ideally, be a distilled version of the Target model itself.

## 4. Practice Lab
The `production_speculative.py` file simulates the Draft/Verify loop, showing how a fast model generates a sequence and a slow model accepts/rejects the tokens in parallel to achieve a massive speedup.
