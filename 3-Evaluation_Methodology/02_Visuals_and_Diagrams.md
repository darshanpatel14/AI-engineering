# Chapter 3: Visuals & Architecture Diagrams

This document illustrates the core evaluation workflows using Mermaid.

## 1. AI-as-a-Judge Workflow
This diagram demonstrates how an evaluation pipeline works in practice. The "AI Judge" requires a strictly defined rubric to work effectively.

```mermaid
graph TD
    A["User Question"] --> B["Target AI Model"]
    B --> C["Generated Response"]
    
    A --> D["AI Judge Model (e.g., GPT-4)"]
    C --> D
    
    E["Prompt Template: Rubric <br/> 'Score 1 to 5 based on Factuality...'"] -.-> D
    
    D --> F["Evaluation Score (e.g., 4/5)"]
    D --> G["Explanation/Justification"]
```

## 2. Semantic Similarity Evaluation (Embeddings)
Instead of exact text matching, modern evaluation converts text to vector embeddings to compare conceptual meaning.

```mermaid
graph LR
    subgraph Generated Output
        G1["'The automobile is fast'"] --> G2["Embedding Model"]
        G2 --> G3["[0.1, 0.8, -0.4...]"]
    end
    
    subgraph Ground Truth Reference
        R1["'The car is quick'"] --> R2["Embedding Model"]
        R2 --> R3["[0.12, 0.75, -0.38...]"]
    end
    
    G3 --> M{"Calculate Cosine Similarity"}
    R3 --> M
    
    M --> O["Similarity Score: 0.94 <br/> (High Semantic Match)"]
```

## 3. Dealing with Position Bias in Comparative Evaluation
When asking an AI Judge to pick between Output A and Output B, it often unfairly favors the second option. The solution is to test twice and swap the order.

```mermaid
flowchart TD
    subgraph Match 1
        M1["Prompt: Which is better? <br/> 1. Model A <br/> 2. Model B"] --> J1{"AI Judge"}
        J1 --> W1["Winner: Model B"]
    end

    subgraph Match 2 (Swapped)
        M2["Prompt: Which is better? <br/> 1. Model B <br/> 2. Model A"] --> J2{"AI Judge"}
        J2 --> W2["Winner: Model A"]
    end
    
    W1 & W2 --> Final{"Are results consistent?"}
    Final --> |Yes| Valid["Valid Match"]
    Final --> |No| Invalid["Tie / Invalid Match"]
```
