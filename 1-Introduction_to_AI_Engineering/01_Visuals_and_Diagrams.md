# Chapter 1: Visuals & Architecture Diagrams

This document translates the key visual concepts and diagrams from Chapter 1 into interactive Mermaid charts for easy reference.

## 1. Autoregressive vs. Masked Language Models (Figure 1-2)
The fundamental difference in how models learn and predict. Autoregressive models (like GPT) only look backward at the context they've already processed, whereas Masked models (like BERT) look at the surrounding context (both before and after).

```mermaid
graph TD
    subgraph Autoregressive LM
        direction LR
        A1[Why] --> A2[does] --> A3[the]
        A1 & A2 & A3 --> |"Context (previous tokens only)"| P1(["Prediction: chicken"])
    end

    subgraph Masked LM
        direction LR
        M1[Why] --> M2[does] --> M3[the] 
        M5[cross] --> M6[the] --> M7[road]
        M1 & M2 & M3 & M5 & M6 & M7 --> |"Context (surrounding tokens)"| M4(["Prediction: chicken"])
    end
```

## 2. The AI Engineering Stack (Figure 1-14)
AI Engineering sits on top of three distinct layers. If you are an application developer, you will spend most of your time in the top layer.

```mermaid
graph TD
    subgraph AI Engineering Stack
        A["Application Development (AI interface, Prompt engineering, Context construction RAG, Evaluation)"]
        B["Model Development (Inference optimization, Dataset engineering, Modeling & training, Evaluation)"]
        C["Infrastructure (Compute management, Data management, Serving, Monitoring)"]
        
        A --- B
        B --- C
    end
```

## 3. Shifting Workflows: ML Engineering vs. AI Engineering (Figure 1-16)
Because Foundation Models are pre-trained and available via API, the traditional development workflow is inverted. You no longer need to start by collecting massive datasets. You can start by building the product using an API, gather user data, and *then* optimize your model.

```mermaid
graph LR
    subgraph Traditional ML Engineering
        D1("1. Gather Data") --> M1("2. Train Model") --> P1("3. Build Product")
    end
    
    subgraph Modern AI Engineering
        P2("1. Build Product via API") --> D2("2. Gather Usage Data") --> M2("3. Optimize/Finetune Model")
    end
```
