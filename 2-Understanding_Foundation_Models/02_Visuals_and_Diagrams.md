# Chapter 2: Visuals & Architecture Diagrams

This document translates the key architectural concepts from Chapter 2 into Mermaid diagrams.

## 1. Sequence-to-Sequence (RNN) vs. Transformer (Figure 2-4)

Prior to Transformers, RNNs processed text sequentially. The Transformer processes inputs in parallel using the Attention mechanism.

```mermaid
graph TD
    subgraph Seq2Seq RNN 
        direction LR
        S1["Input: How"] --> S2["Input: are"] --> S3["Input: you"] --> S4["Hidden State"]
        S4 --> S5["Output: Como"]
        S5 --> S6["Output: estas"]
    end

    subgraph Transformer Attention
        direction LR
        T1["Input: How"] 
        T2["Input: are"]
        T3["Input: you"]
        
        T1 -.-> |Attends to| O1
        T2 -.-> |Attends to| O1
        T3 -.-> |Attends to| O1
        
        O1["Output: Como"] --> |Attends to| O2["Output: estas"]
    end
```

## 2. Post-Training Pipeline: SFT and RLHF (Figure 2-10)
How a raw text-predictor becomes a helpful chatbot.

```mermaid
graph TD
    A[("Raw Internet Data")] --> B["Self-Supervised Pre-training"]
    B --> C["Base Model - Predicts next word"]
    
    D[("Human-curated QA Pairs")] --> E["Supervised Fine-Tuning SFT"]
    C --> E
    E --> F["Instruction-Tuned Model - Follows formatting"]
    
    G[("Human Preference Comparisons - A is better than B")] --> H["Train Reward Model"]
    H --> I["Reinforcement Learning RLHF/PPO"]
    F --> I
    I --> J["Aligned Chatbot - Helpful & Harmless"]
```

## 3. The Decoding Cycle & KV Cache (Figure 9-12 / Context)
When generating tokens, Transformers cache the Key and Value matrices of previous tokens to avoid recalculating the whole prompt on every step.

```mermaid
graph TD
    subgraph Prefill Phase
        P1["Prompt: What is the capital of France?"] --> P2["Process all tokens in parallel"]
        P2 --> P3[("Save to KV Cache")]
    end
    
    subgraph Decode Phase
        D1["Generate Token 1: Paris"] --> D2[("Add 'Paris' to KV Cache")]
        D3["Generate Token 2: is"] --> D4[("Add 'is' to KV Cache")]
        
        P3 -.-> D1
        D2 -.-> D3
    end
```

## 4. Sampling from Logits (Figure 2-14 & 2-15)
How the model converts neural network math into a concrete text prediction.

```mermaid
flowchart LR
    A["Neural Network Output"] -->|"Vector of Size = Vocab Size"| B["Logits: raw scores e.g. 5.2, -1.1, 0.4"]
    B --> C{"Apply Temperature & Softmax"}
    C --> D["Probabilities: e.g. 80%, 15%, 5%"]
    
    D --> E1["Greedy: Always pick 80%"]
    D --> E2["Top-P/Top-K: Sample randomly from top choices"]
```
