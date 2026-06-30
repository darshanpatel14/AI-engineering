# Chapter 7: Visuals & Architecture Diagrams

This document illustrates the architecture of finetuning techniques using Mermaid.

## 1. Reinforcement Learning from Human Feedback (RLHF)
How models are aligned to human preferences.

```mermaid
flowchart TD
    subgraph Step 1: Human Labeling
        P["Prompt: 'Tell me a joke.'"] --> M["Model"]
        M --> A["Output A: (Funny Joke)"]
        M --> B["Output B: (Boring Joke)"]
        
        A --> H["Human Labeler"]
        B --> H
        H -->|Prefers Output A| Data["Preference Dataset"]
    end
    
    subgraph Step 2: Train Reward Model
        Data --> RM["Train Reward Model <br/> (Learns to score jokes high/low)"]
    end
    
    subgraph Step 3: PPO Optimization
        RM -->|Scores Outputs| Opt["PPO Optimizer"]
        Opt -->|Updates Weights to Maximize Score| Final["Aligned Model"]
    end
```

## 2. LoRA (Low-Rank Adaptation) Architecture
How PEFT allows training on consumer hardware.

```mermaid
graph TD
    subgraph Inference Flow (Forward Pass)
        Input["Input Token"] --> Base
        Input --> LoRA
        
        Base["Base Model Weights <br/> (7 Billion Params) <br/> 🔒 FROZEN / READ-ONLY"]
        LoRA["LoRA Adapter Weights <br/> (20 Million Params) <br/> ✏️ TRAINABLE (Updates via Backprop)"]
        
        Base --> Add{{"Addition (+)"}}
        LoRA --> Add
        
        Add --> Output["Output Token"]
    end
    
    style Base fill:#f0f0f0,stroke:#333
    style LoRA fill:#a2d149,stroke:#333
```

## 3. SFT JSONL Structure
Visualizing the required data structure for Supervised Finetuning.

```mermaid
graph LR
    subgraph training_data.jsonl
        L1["Line 1: {messages: [System, User, Assistant]}"]
        L2["Line 2: {messages: [System, User, Assistant]}"]
        L3["Line 3: {messages: [System, User, Assistant]}"]
    end
    
    L1 --> Trainer["Finetuning API <br/> (OpenAI / HuggingFace)"]
    L2 --> Trainer
    L3 --> Trainer
```
