# Chapter 4: Visuals & Architecture Diagrams

This document illustrates the evaluation pipelines and architectures using Mermaid.

## 1. The AI Application Evaluation Workflow (Figure 4-5)
This is the process an AI Engineering team follows to select and evaluate a model for production.

```mermaid
flowchart LR
    subgraph 1. Filter
        A["All Available Models"] --> B{"Filter by Hard Attributes <br/> (Privacy, Cost, License)"}
    end
    
    subgraph 2. Public Evaluation
        B --> C["Public Benchmarks <br/> (MMLU, HumanEval)"]
    end
    
    subgraph 3. Private Evaluation
        C --> D["Task-Specific Evaluation <br/> (Private prompts & metrics)"]
    end
    
    subgraph 4. Production
        D --> E["Online Monitoring <br/> (User feedback, drift detection)"]
    end
```

## 2. Evaluating Factual Consistency: The SAFE Architecture (Figure 4-1)
Google DeepMind's SAFE (Search-Augmented Factuality Evaluator) automatically grades long-form text by breaking it into facts and Googling them.

```mermaid
flowchart TD
    A["Model Generated Response"] --> B["1. AI extracts individual facts"]
    
    B --> F1["Fact 1: The Eiffel Tower is in Paris."]
    B --> F2["Fact 2: It was built in 2012."]
    
    F1 --> G1{"Google Search"}
    F2 --> G2{"Google Search"}
    
    G1 -->|Search confirms| V1["Supported (Valid)"]
    G2 -->|Search refutes| V2["Not Supported (Hallucination)"]
```

## 3. The Centralized Model Gateway (Figure 10-6)
For backend developers, directly hardcoding OpenAI or Anthropic SDKs throughout your codebase is an anti-pattern. You should route all traffic through an internal Model Gateway.

```mermaid
graph TD
    subgraph Internal Microservices
        S1["Customer Support Bot"]
        S2["Data Extraction Job"]
        S3["Text-to-SQL Engine"]
    end
    
    subgraph API Layer
        G{"Internal Model Gateway <br/> (Handles API Keys, Rate Limits, Fallbacks)"}
    end
    
    subgraph Model Providers
        M1["Local Ollama Server"]
        M2["OpenAI API"]
        M3["Anthropic API"]
    end
    
    S1 --> G
    S2 --> G
    S3 --> G
    
    G --> M1
    G --> M2
    G --> M3
```
