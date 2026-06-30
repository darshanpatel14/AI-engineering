# Chapter 9: Visuals & Architecture Diagrams

This document illustrates Inference Optimization techniques using Mermaid.

## 1. The Semantic Caching Architecture
How to bypass expensive LLM inference using a Vector Database cache.

```mermaid
flowchart TD
    User["User Query: <br/> 'What is France's capital?'"] --> Emb["Embedding Model"]
    Emb --> Vec["Query Vector: [0.1, -0.4, 0.8...]"]
    
    Vec --> Cache{{"Vector DB Cache <br/> (Similarity Search)"}}
    
    Cache -->|Similarity > 0.95 <br/> (Found: 'Capital of France')| Hit["Cache Hit!"]
    Hit --> O1["Output: 'Paris' <br/> (Latency: 10ms, Cost: $0)"]
    
    Cache -->|Similarity < 0.95| Miss["Cache Miss"]
    Miss --> LLM["Heavy LLM Inference <br/> (Ollama/OpenAI)"]
    
    LLM --> O2["Output: 'Paris' <br/> (Latency: 2000ms, Cost: $$)"]
    O2 -.->|Save to Cache| Cache
```

## 2. Speculative Decoding Workflow
How to double token generation speed by having a small model draft answers and a large model verify them.

```mermaid
sequenceDiagram
    participant Draft Model (Fast & Small)
    participant Target Model (Slow & Smart)
    
    Note over Draft Model,Target Model: Prompt: "The color of the sky is..."
    
    Draft Model->>Target Model: Drafts 3 tokens rapidly: ["blue", "during", "the"]
    
    Note over Target Model: Target Model verifies all 3 tokens in parallel (One single forward pass!)
    
    Target Model-->>Draft Model: Verifies "blue". Rejects "during". 
    Target Model-->>Target Model: Target Model replaces "during" with "on"
    
    Note over Target Model: Output generated: "...blue on..." (2 tokens output in the time it usually takes for 1)
```

## 3. Static Batching vs. Continuous Batching (vLLM)
Why standard APIs freeze up under load, and why vLLM is the industry standard for serving models.

```mermaid
gantt
    title Standard Static Batching (Inefficient)
    dateFormat X
    axisFormat %s
    section GPU Processing
    Req 1 (Short)      :a1, 0, 3
    Req 2 (Long)       :a2, 0, 8
    Req 3 (Short)      :a3, 0, 4
    Note over a1, a3: Even though Req 1 finished early, the GPU cannot accept new requests until the longest request (Req 2) finishes.

    section Continuous Batching (vLLM)
    Req 1 (Short)      :b1, 0, 3
    Req 4 (New)        :b4, 3, 7
    Req 2 (Long)       :b2, 0, 8
    Req 3 (Short)      :b3, 0, 4
    Req 5 (New)        :b5, 4, 8
    Note over b1, b5: As soon as a request finishes, a new one is instantly slotted in, maximizing GPU usage.
```
