# Chapter 8: Visuals & Architecture Diagrams

This document illustrates the Dataset Engineering pipelines using Mermaid.

## 1. The Data Processing Pipeline
The gauntlet that raw data must survive before it is allowed into a training dataset.

```mermaid
flowchart TD
    Raw[("Raw Data <br/> (Web Scrapes / Logs)")] --> H{"Heuristic Filter <br/> (Length, Punctuation)"}
    
    H -->|Drop| Trash1(["Discarded"])
    H -->|Pass| Dedup{"De-Duplication <br/> (Exact Hash & MinHash)"}
    
    Dedup -->|Duplicate| Trash2(["Discarded"])
    Dedup -->|Unique| PII{"PII Scrubber <br/> (Regex / NLP)"}
    
    PII -->|Redacts PII| Mix{"Data Mixing <br/> (Blend with general data)"}
    
    Mix --> Final[("Final High-Quality <br/> JSONL Training Dataset")]
```

## 2. Synthetic Data Generation (Self-Instruct)
How to use a powerful "Teacher" model to generate data to train a smaller "Student" model.

```mermaid
flowchart TD
    subgraph 1. Generation
        Seed["Human writes 5 'Seed' Prompts"] --> Gen{"Teacher Model <br/> (e.g. GPT-4)"}
        Gen -->|Generates| SynP["100 New Synthetic Prompts"]
    end
    
    subgraph 2. Answer Creation
        SynP --> Ans{"Teacher Model"}
        Ans -->|Generates answers| Dataset["100 Prompt-Answer Pairs"]
    end
    
    subgraph 3. Filtering & Training
        Dataset --> Filter["Quality Filters"]
        Filter --> SFT{"Student Model <br/> (e.g. Llama-3 8B)"}
        SFT -->|Learns| Tuned["Finetuned Student"]
    end
```
