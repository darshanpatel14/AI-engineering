# Chapter 10: Visuals & Architecture Diagrams

This document illustrates system architectures using Mermaid.

## 1. The Centralized Model Gateway
How backend teams abstract away AI providers for security, logging, and failovers.

```mermaid
graph TD
    subgraph Internal Client Apps
        S1["Customer Support Bot"]
        S2["Code Copilot"]
        S3["Data Extraction Script"]
    end
    
    subgraph The Model Gateway (Backend)
        G_Auth{"Auth & Rate Limiting"}
        G_PII{"PII Scrubber"}
        G_Route{"Model Router & Failover"}
        G_Log[("Telemetry DB <br/> (Logs Prompts/Responses)")]
    end
    
    subgraph Model Providers
        M1["OpenAI API"]
        M2["Anthropic API"]
        M3["Local Ollama Server"]
    end
    
    S1 --> G_Auth
    S2 --> G_Auth
    S3 --> G_Auth
    
    G_Auth --> G_PII
    G_PII --> G_Route
    G_Route -.->|Async Save| G_Log
    
    G_Route -->|Primary| M1
    G_Route -.->|Fallback if Primary fails| M2
    G_Route -->|Sensitive Data Routing| M3
```

## 2. The Data Flywheel (Feedback Loop)
How user feedback turns into better models.

```mermaid
flowchart LR
    User["End User"] -->|Clicks 👎| Feed["Feedback Database"]
    
    Feed --> Human["AI Engineers / Labelers"]
    Human -->|Analyzes failures & <br/> writes perfect answers| SFT[("New SFT Dataset")]
    
    SFT --> Train{"Finetuning Pipeline <br/> (LoRA)"}
    Train --> Model["Upgraded Model v2.0"]
    
    Model --> User
```

## 3. Shadow Mode Deployment
Testing models in production without risking user experience.

```mermaid
flowchart TD
    User["User Query: 'Write a python script'"] --> Route{"Gateway Router"}
    
    Route -->|Live Traffic| V1["Model v1.0 (Live)"]
    Route -->|Shadow Traffic| V2["Model v2.0 (Candidate)"]
    
    V1 -->|Returns response to user| User
    
    V2 -->|Response suppressed| DB[("Shadow Analytics DB")]
    V1 -.->|Logs response for comparison| DB
    
    DB --> Eng["Engineers compare V1 vs V2 <br/> offline before launching V2"]
```
